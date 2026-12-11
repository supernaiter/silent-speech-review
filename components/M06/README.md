# M06 Decoding

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## aam-shape-versus-appearance-features

- Table: [`aam-shape-versus-appearance-features.csv`](aam-shape-versus-appearance-features.csv) (7345 slot-filled, 193 pattern match, usual design in 2, 5 read in full)
- Inclusion rule: Lip-reading decoders of one filtered lip-reading decoder population (the study record names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; non-decoders removed by a checked list and a recognizer-term filter; versions merged by record key, real title and a checked pair list; target excluded), dated against 2009-09 (AVSP 2009, 10-13 September 2009): 76 prior (before 2009-03) in the collection plus one decoder outside it found through a prior decoder's citation (Movellan 1995), 77 prior in all; 7 [concurrent] (2009-03 to 2010-03); 783 [later]; Matthews et al. 2002, the paper's reference [5], merged with its conference version Matthews et al. 1998. A decoder counts as a matched shape-versus-appearance comparison when its own experiment trains the same recognizer on the same data and split with shape-only lip features (contour, landmark or AAM shape parameters) and with features that carry appearance (grey-level profiles, AAM texture or combined parameters, pixel transforms), and reports both. Boundary: comparisons across different datasets or speakers, related-work mentions, and combinations without a shape-only arm are excluded.
- Used in: [Comparison of human and machine-based lip-reading](../../reviews/comparison-of-human-and-machine-based-lip-reading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Speechreading using shape and intensity information | 1996 | Sec. 7 |
| Lipreading Using Shape, Shading and Scale | 1998 | Abstract; Table 2 |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| Comparing Visual Features for Lipreading | 2009 |  |

## air-and-body-conducted-channel-fusion

- Table: [`air-and-body-conducted-channel-fusion.csv`](air-and-body-conducted-channel-fusion.csv) (7345 slot-filled, 68 pattern match, usual design in 42, 2 read in full)
- Inclusion rule: Speech studies that feed an air-microphone channel and a skin-, bone- or tissue-conducted channel from the same talker into one model or feature mapping (enhancement, conversion or recognition). Boundary: systems that use the conducted channel only for voice activity detection are counted by pattern only; reviews count as pattern matches; versions count once.
- Used in: [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../../reviews/nasovoce/)

## appearance-feature-mean-removal-and-roi-shift

- Table: [`appearance-feature-mean-removal-and-roi-shift.csv`](appearance-feature-mean-removal-and-roi-shift.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Visual-only or audio-visual speech recognizers of one filtered lip-reading decoder population (optical-camera input and a lip-reading, VSR or AVSR term in the study record, or such a term in the title), versions merged by real title, non-decoders removed; every prior decoder labelled from its main text by its own visual features (appearance features from mouth-region pixels: raw or subsampled pixels, PCA, DCT, LDA, sieves, appearance models; or shape and contour parameters only), by per-utterance mean removal of appearance features or of image intensity, and by any test or training procedure for mouth-region position errors. Boundary: features only cited in related work do not count; a study with both shape and appearance features counts as appearance; perception, synthesis, tracking-only and corpus papers are excluded; dated against 2005-07.
- Used in: [Problems associated with current area-based visual speech feature extraction techniques](../../reviews/problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques/)

## articulator-video-spatiotemporal-front-end

- Table: [`articulator-video-spatiotemporal-front-end.csv`](articulator-video-spatiotemporal-front-end.csv) (7345 slot-filled, 1342 pattern match, usual design in 380, 5 read in full)
- Inclusion rule: Include studies that decode text, speech or acoustic features from video of the articulators (lip or face camera, ultrasound tongue imaging) with a trained network, and classify how temporal context enters the image front end: 3D (spatiotemporal) convolution over a frame stack, factorized (2+1)D convolution, a frame-wise 2D CNN followed by a recurrent layer, a temporal convolution network, or ConvLSTM. Boundary: hand-crafted features without a learned front end, audio-only models, contour tracking without speech output and reviews still count as pattern matches (an upper bound); a study can match several designs; versions count once by key.
- Used in: [3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces](../../reviews/3d-convolutional-neural-networks-for-ultrasound-based-silent-speech-interfaces/), [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../../reviews/audio-visual-speech-recognition-is-worth-32x32x8-voxels/), [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../../reviews/fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/), [Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition](../../reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks/), [Silent Speech and Emotion Recognition from Vocal Tract Shape Dynamics in Real-Time MRI](../../reviews/silent-speech-and-emotion-recognition-from-vocal-tract-shape-dynamics-in-real-time-mri/), [Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video](../../reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video/)

## articulatory-intermediate

- Table: [`articulatory-intermediate.csv`](articulatory-intermediate.csv) (7345 slot-filled, 12 pattern match, usual design in 2, 44 read in full)
- Inclusion rule: Include studies with a decoding pathway that first decodes an explicit articulatory representation (measured or estimated movement trajectories of the articulators, articulatory features or phonological categories) from non-acoustic signals (neural activity, EMG, video, ultrasound, etc.) and then converts it in a next stage to acoustic features, speech waveforms or symbol sequences. Boundary: exclude those whose input itself is an articulatory measurement (EMA, PMA, ultrasound) and that do not decode an articulatory representation as an intermediate. Exclude those that estimate articulation from acoustics and then return to speech (acoustic input). Exclude those that use articulation only as an auxiliary loss or regularization without placing it in the middle of the pathway. Exclude those that only decode an articulatory representation with no next stage. Exclude mentions in reviews or citations only. Count different versions of the same study as one item.
- Used in: [Articulatory Feature Prediction from Surface EMG during Speech Production](../../reviews/articulatory-feature-prediction-from-surface-emg-during-speech-production/), [SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning](../../reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning/), [Speech synthesis from neural decoding of spoken sentences](../../reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Articulatory Feature Prediction from Surface EMG during Speech Production | 2025 | Abstract |
| doi-10.1038-s41586-019-1119-1 |  | Abstract, Methods "Neural decoder" |
| Overt speech decoding from cortical activity: a comparison of different linear methods | 2023 | Abstract (Methods), §2.6.3 |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  | Abstract |
| Overt speech decoding from cortical activity: a comparison of different linear methods | 2023 | Abstract (Methods), §2.6.3 |

## articulatory-recognizer-unit-and-context-modeling

- Table: [`articulatory-recognizer-unit-and-context-modeling.csv`](articulatory-recognizer-unit-and-context-modeling.csv) (7345 slot-filled, 118 pattern match, usual design in 10, 6 read in full)
- Inclusion rule: Recognizers of phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (surface EMG, ultrasound, EMA/PMA, EPG, radar, neural recordings), classified by acoustic-model unit design: context-independent phone or word units; context-dependent phone units (triphones, decision-tree clustered); phonetic or articulatory feature (PF/AF) detectors combined with phone models as parallel streams; and data-driven bundling of interdependent PFs into clustered feature models. Boundary: acoustic-input recognizers (the acoustic-ASR AF lineage the target cites), lip-video-only recognizers, AF prediction with no word or phone recognizer, perception studies and reviews are excluded; versions count once. Dated population reused from the published M06/articulatory-signal-speech-recognizer table (12 prior unique studies before 2009-06).
- Used in: [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../../reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition/), [Towards a Practical Silent Speech Recognition System](../../reviews/towards-a-practical-silent-speech-recognition-system/), [Towards Continuous Speech Recognition Using Surface Electromyography](../../reviews/towards-continuous-speech-recognition-using-surface-electromyography/), [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../../reviews/visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Modeling Coarticulation in EMG-based Continuous Speech Recognition |  |  |
| Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture | 2007 |  |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography | 2008 |  |
| Towards Continuous Speech Recognition Using Surface Electromyography | 2006 |  |
| isca-wand09_interspeech |  |  |

## articulatory-signal-continuous-phone-recognition

- Table: [`articulatory-signal-continuous-phone-recognition.csv`](articulatory-signal-continuous-phone-recognition.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Recognizers that output phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound tongue imaging with or without lip video, surface EMG, EMA or EPG, laryngograph only together with such a signal, EEG) and report a recognition score; dated against the target first public 2007-08 (prior before 2007-02; [concurrent] 2007-02 to 2008-02). Boundary: systems that take the speech signal at test (AVSR with audio, tissue-conducted or NAM microphones, ultrasonic Doppler added to audio, acoustic-to-articulatory inversion), visuo-acoustic mappings without a recognizer, acquisition or phonetics studies, lip-video-only recognizers and reviews are excluded; versions of one paper are merged; a different paper reporting the same experiment counts as a separate same-group study.
- Used in: [Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips](../../reviews/continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Session Independent Non-Audible Speech Recognition Using Surface Electromyograph |  |  |
| Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Arc |  |  |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speec |  |  |
| Towards Continuous Speech Recognition Using Surface Electromyography |  |  |
| Speech Recognition Using EMG; Mime Speech Recognition |  |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface |  |  |
| Continuous Speech Recognition Using Articulatory Data |  |  |
| Brain wave recognition of words |  |  |
| isca-hueber08b_interspeech |  |  |
| Hidden Markov Model Classification of Myoelectric Signals in Speech |  |  |
| Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography |  |  |
| Automatic Speech Recognition Experiments with Articulatory Data |  |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition |  |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data |  |  |

## articulatory-signal-speech-recognizer

- Table: [`articulatory-signal-speech-recognizer.csv`](articulatory-signal-speech-recognizer.csv) (7345 slot-filled, 118 pattern match, usual design in 10, 5 read in full)
- Inclusion rule: Studies that recognize phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound, surface or intramuscular EMG, EMA/PMA or magnetic sensing, EPG, radar, ECoG, intracortical, EEG/MEG), classified by full-text pattern (reference list removed) by recognizer family: HMM (with GMM or other emission models), neural network, SVM, DTW. Boundary: exclude studies whose recognizer takes acoustic input at test (AVSR with audio, NAM or whisper microphones, acoustic-to-articulatory inversion), lip-video-only lipreading, perception or neuroscience studies without a recognizer, and reviews; versions of one study count once; earlier versions of the target system are merged with the target.
- Used in: [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../../reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/), [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../../reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/), [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../../reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/), [Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network](../../reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm/), [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../../reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/)

## articulatory-speech-synthesis-recognition-intermediate

- Table: [`articulatory-speech-synthesis-recognition-intermediate.csv`](articulatory-speech-synthesis-recognition-intermediate.csv) (7345 slot-filled, 202 pattern match, usual design in 40, 4 read in full)
- Inclusion rule: Systems that generate speech audio from measured non-acoustic articulatory or muscle signals of a speaker (EMA, PMA, ultrasound, real-time MRI, surface EMG, articulator video), classified by whether the signal is mapped directly to acoustic or synthesizer parameters or first decoded into phones, phone states or text that then drive synthesis. Boundary: acoustic-to-articulatory inversion, talking heads, articulatory synthesizers driven by model parameters rather than measurements, neural-recording decoders, recognition-only systems, reviews and corpora without a synthesis result are excluded; auxiliary phone losses inside a direct mapping count as direct; versions merged.
- Used in: [Investigating Speech Reconstruction for Laryngectomees for Silent Speech Interfaces](../../reviews/investigating-speech-reconstruction-for-laryngectomees-for-silent-speech-interfaces/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Speaker dependent articulatory-to-acoustic mapping using real-time MRI of the vocal tract |  |  |
| Digital Voicing of Silent Speech |  |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis | 2020 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Data driven articulatory synthesis with deep neural networks | 2016 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| A silent speech system based on permanent magnet articulography and direct synthesis |  |  |
| A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy | 2018 |  |
| TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos | 2021 |  |
| EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals | 2017 |  |
| doi-10.1109-taslp-2017-2757263 | 2017 |  |
| Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics | 2017 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces | 2016 |  |
| doi-10.1587-transinf-2019edp7211 | 2020 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications | 2014 |  |
| Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography | 2016 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| Articulatory-based conversion of foreign accents with deep neural networks | 2015 |  |
| Robust articulatory speech synthesis using deep neural networks for BCI applications | 2014 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a Pilot Study | 2015 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| isca-csapo20b_interspeech |  |  |
| Codebook Clustering for Unit Selection based EMG-to-Speech Conversion |  |  |
| Investigating Objective Intelligibility in Real-Time EMG-to-Speech Conversion |  |  |
| CSL-EMG Array: An Open Access Corpus for EMG-to-Speech Conversion |  |  |
| Articulatory synthesis using corpus-based estimation of line spectrum pairs | 2005 |  |
| Relying on critical articulators to estimate vocal tract spectra in an articulatory-acoustic database | 2010 |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary | 2017 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA |  |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface |  |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface |  |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database | 1998 |  |
| Articulatory copy synthesis from cine X-ray films | 2013 |  |
| Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks |  |  |
| Towards unsupervised articulatory resynthesis of German utterances using EMA data | 2009 |  |
| isca-taguchi18_interspeech |  |  |
| isca-toth09_interspeech |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Articulatory VCV Synthesis from EMA Data | 2012 |  |
| Articulatory Synthesis of French Connected Speech from EMA Data | 2013 |  |
| Articulatory Synthesis based on Real-Time Magnetic Resonance Imaging Data |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| isca-hueber08_interspeech |  |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph |  |  |

## articulatory-to-acoustic-mapping-family

- Table: [`articulatory-to-acoustic-mapping-family.csv`](articulatory-to-acoustic-mapping-family.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include decoders in this setting: decoders that synthesize speech audio or acoustic synthesis parameters from measured articulatory signals: point tracking (EMA, PMA), ultrasound with or without lip video, surface EMG; excluded: acoustic-to-articulatory inversion, talking heads, recognisers, body-conducted acoustic input, articulatory synthesizers driven by targets rather than measurements, corpora and reviews; versions merged by title. Prior = first public before 2014-03 (target first public 2014-09); [concurrent] 2014-03 to 2015-03; [later] after 2015-03. Classified by the mapping from articulatory to acoustic features: lookup or unit selection, GMM or HMM regression, linear, network with one hidden layer, network with more than one hidden layer, model-based articulatory synthesizer driven by measured data. The decoders the target cites are included; cited works outside the setting are listed under excluded_cited.
- Used in: [Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach](../../reviews/conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/), [Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications](../../reviews/robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications/)

## articulography-to-speech-synthesis

- Table: [`articulography-to-speech-synthesis.csv`](articulography-to-speech-synthesis.csv) (7345 slot-filled, 69 pattern match, usual design in 40, 3 read in full)
- Inclusion rule: Include studies that synthesize speech audio from measured articulatory kinematics (EMA, PMA or other magnetic tracking) and report how acoustic features are turned into a waveform. Boundary: exclude acoustic-to-articulatory inversion, talking-head animation and articulatory synthesizers driven by model parameters rather than measurements; count versions once.
- Used in: [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../../reviews/a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/), [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../../reviews/articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/), [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../../reviews/ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/), [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../../reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/)

## attention-seq2seq-decoding

- Table: [`attention-seq2seq-decoding.csv`](attention-seq2seq-decoding.csv) (36 confirmed, 115 candidates read, 441 unread)
- Inclusion rule: Include studies that autoregressively output symbol sequences such as characters, words or phonemes from non-audio input such as video, biosignals or neural signals (including combined audio-visual input) with an attention-based encoder-decoder (including sequence-to-sequence and Transformer decoders), and report evaluation results. Boundary: exclude those that use attention only for feature extraction or word classification, and those that use only CTC (including Transformer encoder + CTC). Exclude those whose output is speech features (speech synthesis). The CTC-attention combination (hybrid) has an attention decoder and is included. Audio-only ASR is out of scope. Count different versions of the same study as one item.
- Used in: [Lip Reading Sentences in the Wild](../../reviews/lip-reading-sentences-in-the-wild/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip Reading Sentences in the Wild | 2017 | §2.3, §6 |
| Can DNNs Learn to Lipread Full Sentences? |  | Abstract |
| Deep Lip Reading: a comparison of models and an online application |  | Abstract, §1 |
| Large-Scale Visual Speech Recognition |  | Table 3 (ledger comparison row) |
| Deep Audio-Visual Speech Recognition |  | §3, Table 2 |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  | Ledger M12 |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  | Ledger |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 | §3 |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers |  | Ledger |
| EEG based Continuous Speech Recognition using Transformers | 2020 | Abstract |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  | Title and ledger |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition |  | Ledger |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition |  | Ledger |
| "Notic My Speech" -- Blending Speech Patterns With Multimedia |  | Ledger M06 |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  | Abstract |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 | Ledger |
| Lip reading using external viseme decoding |  | Ledger |
| Fusing information streams in end-to-end audio-visual speech recognition |  | §5 |
| Sub-word Level Lip Reading With Visual Attention |  | Ledger |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  | Ledger |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 | §3 |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding | 2026 | §3 |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 | Ledger |
| Discriminative Multi-modality Speech Recognition | 2020 | Ledger M06 |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading | 2019 | Ledger M06 |
| Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture | 2018 | Ledger M06 |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 | Ledger |
| doi-10.3390-app13116521 | 2023 | §3 |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 | Ledger |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 | Ledger |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 | Ledger |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision | 2021 | Ledger |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 | Ledger |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 | Ledger |
| SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition | 2022 | Ledger M06 |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 | §3 |

## audio-visual-speech-activity-fusion

- Table: [`audio-visual-speech-activity-fusion.csv`](audio-visual-speech-activity-fusion.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Audio-visual speech-activity detectors: systems that output speech/non-speech or active-speaker decisions from a microphone signal and face or lip video together. Visual-only, audio-only and non-camera detectors, recognisers, enhancement and separation systems, datasets, toolkits, challenge descriptions, perception studies and surveys removed; versions merged by title; target excluded; audio-visual detectors the target cites added (three are outside the collection and counted separately). Dated against 2021-08 (Interspeech 2021): prior before 2021-02, [concurrent] 2021-02 to 2022-02, [later] after. Each study labelled by fusion design: decision-level combination, feature or hidden-state concatenation, kernel product, learned weights, attention, bilinear pooling. A design named only in related work does not count.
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

## audio-visual-speech-restoration

- Table: [`audio-visual-speech-restoration.csv`](audio-visual-speech-restoration.csv) (7345 slot-filled, 92 pattern match, usual design in 54, 2 read in full)
- Inclusion rule: Studies that restore a target speaker's speech from talking-face or lip video together with damaged input audio (additive noise, competing talkers, or missing segments): audio-visual speech enhancement, separation, inpainting or resynthesis. The design compared is how the restored speech is produced: a mask or filter applied to the noisy mixture, generative resynthesis (vocoder, diffusion, flow matching), inpainting of gaps from the audio context and the video, and conditioning on a transcript or predicted text. Boundary: video-to-speech without input audio, text-only audio-visual recognition and talking-head generation are excluded; a study counts under every design its full text names (upper bound, related-work mentions included); versions count once by ledger key.
- Used in: [Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models](../../reviews/read-my-lips-context-aware-lip-reading-using-language-and-audio-visual-models/)

## av-recognizer-stream-integration-and-asynchrony

- Table: [`av-recognizer-stream-integration-and-asynchrony.csv`](av-recognizer-stream-integration-and-asynchrony.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Audio-visual speech recognizers (acoustic and lip or face video combined for recognition, with an error-rate or accuracy result), first public before 2000-03, each labelled from its main text by task (isolated words or letters vs connected or continuous strings), by how the streams are combined (one classifier on concatenated features; separate audio and visual models combined in step during decoding; separate models allowed to drift out of step within a word or sub-word unit), by whether the out-of-step structure is learned from data (pruned composite states or asynchrony duration models), and by whether the stream weight follows an estimate of the noise at test time. Boundary: perception and psychophysics studies, visual-only lip readers, synthesis, coding, tracking, speaker identification and frameworks with no recognition result are excluded; versions are merged by real title; works first public 2000-03 to 2001-03 are [concurrent] and later ones [later], listed but not counted; the target is excluded.
- Used in: [Audio-Visual Speech Modeling for Continuous Speech Recognition](../../reviews/audio-visual-speech-modeling-for-continuous-speech-recognition/)

## avletters-cuave-learned-visual-features

- Table: [`avletters-cuave-learned-visual-features.csv`](avletters-cuave-learned-visual-features.csv) (7345 slot-filled, 91 pattern match, usual design in 11, 6 read in full)
- Inclusion rule: Speech recognizers (visual-only or audio-visual) that report recognition results on AVLetters, AVLetters2 or CUAVE, merged by real title, plus every speech decoder the target cites that has a record in the collection; candidates are the records whose title or component text names AVLetters or CUAVE and every record whose main text names them. Boundary: speaker identification, voice activity detection, mouth tracking, annotation tools, surveys, theses and works that name the corpora only in related work or references are excluded. Prior = first public before 2010-12, [concurrent] 2010-12 to 2011-12, [later] after (target first public 2011-06, ICML 2011).
- Used in: [Multimodal Deep Learning](../../reviews/multimodal-deep-learning/)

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

## avletters2-speaker-independent-letter-recognition

- Table: [`avletters2-speaker-independent-letter-recognition.csv`](avletters2-speaker-independent-letter-recognition.csv) (7345 slot-filled, 34 pattern match, usual design in 8, 6 read in full)
- Inclusion rule: Recognizers that report a visual-only test result on AVLetters2 (any protocol, the A-F subset included), merged by real title, plus every AVLetters2 decoder the target cites and every earlier AVLetters2 result listed in the comparison table of the closest prior; each labelled by design (hand-engineered features with HMM, kernel or forest classifier; learned features; CNN with a recurrent back end; attention) and by protocol (five-fold speaker-held-out 26-letter accuracy as defined by Cox et al. 2008, or another split). Boundary: audio at test, unsupervised-only use of the corpus, related-work or corpus-overview mentions, theses that collect included papers, and surveys are excluded; dated against 2026-03 (prior before 2025-09, [concurrent] 2025-09 to 2026-09, [later] after).
- Used in: [Automatic lipreading using convolutional neural networks and orthogonal moments](../../reviews/automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/), [Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition](../../reviews/neural-network-based-on-convolutional-recurrent-layers-and-an-attention-mechanism-for-visual-spe/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The challenge of multispeaker lip-reading |  |  |
| Comparison of human and machine-based lip-reading |  |  |
| Which phoneme-to-viseme maps best improve visual-only computer lip-reading? |  |  |
| Speaker-independent machine lip-reading with speaker-dependent viseme classifiers |  |  |
| Phoneme-to-viseme mappings: the good, the bad, and the ugly |  |  |
| Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals |  |  |
| Dense Multimodal Fusion for Hierarchically Joint Representation |  |  |
| End-to-End Visual Speech Recognition for Small-Scale Datasets |  |  |
| Automatic lipreading using convolutional neural networks and orthogonal moments |  |  |
| Unsupervised Random Forest Manifold Alignment for Lipreading |  |  |
| Lip-based visual speech recognition system |  |  |
| Temporal Multimodal Learning in Audiovisual Speech Recognition |  |  |
| Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition |  |  |

## avsr-acoustic-condition-conditioning

- Table: [`avsr-acoustic-condition-conditioning.csv`](avsr-acoustic-condition-conditioning.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: AVSR decoders whose record names audio-visual speech recognition, merged by title and version, target excluded, dated against 2026-09 (Interspeech 2026): prior before 2026-03, [concurrent] 2026-03 to 2027-03; 270 unique studies (235 prior, 32 [concurrent], 3 date unresolved; Interspeech 2026 papers counted as [concurrent]), including the recogniser the target cites in its related work (isca-li24v-multichannelav). Each study labelled from every main-text passage matching noise, environment or SNR embedding, estimation, classification or prediction: does the recogniser receive, at use time, an estimate of the acoustic condition (noise type or level, SNR, environment) as an input that conditions fusion or selects parameters. Boundary: SNR assumed known or fixed per test condition, noise labels predicted only as an output, reliability scores that do not estimate noise type or level, related-work mentions and reference entries are excluded.
- Used in: [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../../reviews/adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/)

## avsr-audio-feature-denoising

- Table: [`avsr-audio-feature-denoising.csv`](avsr-audio-feature-denoising.csv) (7345 slot-filled, 349 pattern match, usual design in 29, 2 read in full)
- Inclusion rule: Studies whose ledger names audio-visual speech recognition (AVSR) (the 349-study population of M06/avsr-audio-stream-input-representation), classified by whether their full text names a learned denoiser of the audio features (denoising autoencoder or a neural feature/speech enhancement network), any audio enhancement (spectral subtraction, Wiener filtering, speech or feature enhancement, noise reduction, denoising), and MFCC or filterbank features. Boundary: a study counts under every design its text names, related-work mentions included (upper bound); versions count once by key; the target is excluded; dated against the target's first public month 2014-12.
- Used in: [Audio-visual speech recognition using deep learning](../../reviews/audio-visual-speech-recognition-using-deep-learning/), [Discriminative Multi-modality Speech Recognition](../../reviews/discriminative-multi-modality-speech-recognition/), [Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition](../../reviews/visual-context-driven-audio-feature-enhancement-for-robust-end-to-end-audio-visual-speech-recognition/)

## avsr-audio-stream-input-representation

- Table: [`avsr-audio-stream-input-representation.csv`](avsr-audio-stream-input-representation.csv) (7345 slot-filled, 349 pattern match, usual design in 182, 4 read in full)
- Inclusion rule: Studies whose ledger names audio-visual speech recognition (AVSR), classified by the audio-stream input their full text names: raw waveform fed to a learned front-end, or hand-designed spectral features (log-Mel filterbank, MFCC, spectrogram). Boundary: a study counts under every representation its text names (upper bound); visual-only lip reading without an audio stream is out; audio-visual speech enhancement without recognition is out unless the ledger names AVSR; versions count once by key.
- Used in: [End-to-End Audio-Visual Speech Recognition with Conformers](../../reviews/end-to-end-audio-visual-speech-recognition-with-conformers/), [End-to-End Audiovisual Speech Recognition](../../reviews/end-to-end-audiovisual-speech-recognition/), [Recurrent Neural Network Transducer for Audio-Visual Speech Recognition](../../reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition/)

## avsr-encoder-compression

- Table: [`avsr-encoder-compression.csv`](avsr-encoder-compression.csv) (7345 slot-filled, 83 pattern match, usual design in 262, 7 read in full)
- Inclusion rule: Studies of the shared sentence-level lip-reading / VSR / AVSR decoder population (403 unique) labelled by the compression stage applied to the recogniser: (a) teacher-student distillation into a smaller student for efficiency, (b) pruning or sparsity (structured or unstructured), (c) joint distillation and structured pruning, (d) none. Labels come from reading every keyword hit (distil, student, prune, sparsity, model compression; reference lists cut) for prior, [concurrent] and date-unresolved studies. Boundary: related-work or future-work mentions, beam or lattice pruning in decoding, data sparsity, mixture-of-experts gating, self-distillation for representation learning and audio-to-video distillation without a smaller student are not compression designs; efficient architectures designed from scratch (AVEC, Branchformer, DCIM-AVSR) are design choices, not compression stages.
- Used in: [Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition](../../reviews/efficient-noise-robust-hybrid-audiovisual-encoder-with-joint-distillation-and-pruning-for-audiovisua/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers |  |  |
| ASR is all you need: cross-modal distillation for lip reading |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels |  |  |
| Robust Self-Supervised Audio-Visual Speech Recognition |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video |  |  |
| Training Strategies for Improved Lip-reading |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition |  |  |
| LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data |  |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition |  |  |
| JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Enhancing CTC-Based Visual Speech Recognition |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| arxiv-2507.02530 | 2025 |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models |  |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening |  |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading |  |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation | 2025 |  |
| doi-10.1186-s13636-024-00345-7 | 2024 |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers | 2020 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| isca-bilmes10_interspeech |  |  |
| isca-dong05_interspeech |  |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition | 2023 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| An audio-visual speech recognition framework based on articulatory features | 2007 |  |
| isca-hakamata06_interspeech |  |  |
| isca-hori05b_interspeech |  |  |
| isca-kristjansson06_interspeech |  |  |
| isca-shillingford19_interspeech |  |  |
| isca-yang10_interspeech |  |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |

## avsr-frame-classifier-hybrid

- Table: [`avsr-frame-classifier-hybrid.csv`](avsr-frame-classifier-hybrid.csv) (7345 slot-filled, 1011 pattern match, usual design in 29, 4 read in full)
- Inclusion rule: Recognizers that take both audio and mouth video and output words or speech units (perception, synthesis, enhancement, separation, lip-tracking-only and database-only studies, and visual-only or audio-only recognizers excluded; versions merged by title; recognizers the target cites added; target excluded), dated against 2005-09, each labelled for the frame or state scorer: SVM, neural network (TDNN, MLP, hybrid ANN/HMM) or generative HMM/Gaussian mixture. Boundary: SVMs used only for face or lip detection do not count.
- Used in: [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../../reviews/audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/)

| Paper | Year | Evidence |
| --- | --- | --- |
| On the Integration of Auditory and Visual Parameters in an HMM-based ASR | 1996 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition | 2000 |  |
| Audio visual speech recognition and segmental master slave HMM | 1997 |  |
| isca-berthommier01-srs | 2001 |  |
| isca-cox97_avsp | 1997 |  |
| Lip-reading based on a fully automatic statistical model | 2002 |  |
| See me, hear me: integrating automatic speech recognition and lip-reading | 1994 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| isca-goecke05_avsp | 2005 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition | 2001 |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system | 2000 |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition | 2001 |  |
| DCT-based video features for audio-visual speech recognition | 2002 |  |
| isca-heckmann03_avsp | 2003 |  |
| isca-hong04_koreanvowel | 2004 |  |
| isca-huang03_avsp | 2003 |  |
| isca-huang05d_interspeech | 2005 |  |
| isca-huang05e_interspeech |  |  |
| isca-jourlin97_avsp | 1997 |  |
| isca-krone97_avsp | 1997 |  |
| isca-liu02_icslp | 2002 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition | 2001 |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition | 2002 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Speech recognition using motion based lipreading | 2004 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition | 1996 |  |
| isca-matthews98_avsp | 1998 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights | 2000 |  |
| isca-patterson01_avsp | 2001 |  |
| Stream confidence estimation for audio-visual speech recognition | 2000 |  |
| AUTOMATIC SPEECHREADING OF IMPAIRED SPEECH | 2001 |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans | 2001 |  |
| Audio-Visual Speech Recognition in Challenging Environments | 2003 |  |
| isca-potamianos97_avsp | 1997 |  |
| isca-rogozan97_avsp | 1997 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| isca-shdaifat05_interspeech | 2005 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Medium vocabulary continuous audio-visual speech recognition | 2002 |  |
| isca-yoshinaga03_avsp | 2003 |  |
| Channel Separability in the Audio-Visual Integration of Speech: A Bayesian Approach | 1996 |  |
| Robust Sensor Fusion: Analysis and Application to Audio Visual Speech Recognition | 1998 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |

## avsr-fusion-stage-selection

- Table: [`avsr-fusion-stage-selection.csv`](avsr-fusion-stage-selection.csv) (7345 slot-filled, 349 pattern match, usual design in 229, 8 read in full)
- Inclusion rule: AVSR decoders (audio plus lip or face video, recognising text) classified by where and how audio and visual streams are fused inside the encoder: input-dependent selection of one intermediate fusion stage (per utterance, at inference) counts as the target design; fusion at several fixed encoder stages and aggregation of all-layer features are recorded separately; per-time-step or per-stream reliability weighting, pruning of audio-visual feature pairs and offline choice of one layer for feature extraction are not stage selection; surveys, datasets without a decoder, separation or enhancement without recognition, perception studies excluded; versions merged; target and its aliases excluded; dated against 2026-05 (arXiv:2605.01673 v1).
- Used in: [Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning](../../reviews/delayed-commitment-for-representation-readiness-in-stage-wise-audio-visual-learning/)

## avsr-information-bottleneck-regularisation

- Table: [`avsr-information-bottleneck-regularisation.csv`](avsr-information-bottleneck-regularisation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Audio-visual speech recognition systems (the 349-study population of the earlier AVSR topic tables, versions merged by title and arXiv id; datasets, corpora, challenge overviews, reviews, lip-to-speech and human or clinical perception studies excluded; two AVSR systems cited by the target added), dated against the target first public month 2026-06: prior before 2025-12, [concurrent] 2025-12 to 2026-12. Design label per included study: a variational or information-bottleneck regulariser on a stream representation (stochastic latent with a KL term to a prior, or an information-bottleneck objective), assigned at every main-text match of information-bottleneck, variational, KL or reparameterisation wording; studies without such wording are labelled without the design. LLM-decoder subset labelled at the matching passages: LLM decoder, noise test at stated SNRs, regulariser on LLM hidden states. Boundary: Bayesian weights and KL distillation or consistency losses are not a bottleneck on representations; any-signal counterexamples searched with the same wording over all main texts.
- Used in: [VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition](../../reviews/vib-avsr-variational-information-bottleneck-for-noise-robust-llm-based-audio-visual-speech-recogniti/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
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
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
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
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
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
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Learn2Talk: 3D Talking Face Learns from 2D Talking Face |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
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
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2026 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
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
| Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Robust LLM-based AVSR with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning |  |  |
| Delayed Perceptual Commitment: Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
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
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Bluetooth Coupling in Hearing Aids: Effect on Audiovisual Speech Recognition and Quality Rating of Compressed Speech in Older Individuals with Sloping Hearing Loss | 2022 |  |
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
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Intermodal timing cues for audio-visual speech recognition | 2004 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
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
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis |  |  |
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
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| An agent-based framework for auditory-visual speech investigation | 2005 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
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
| Audio-Visual Wake Word Spotting in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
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
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan | 2017 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devic | 2023 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |
| The Natural Statistics of Audiovisual Speech | 2009 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels | 2023 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |

## avsr-mixture-of-experts-capacity

- Table: [`avsr-mixture-of-experts-capacity.csv`](avsr-mixture-of-experts-capacity.csv) (319 slot-filled, 349 pattern match, usual design in 242, 4 read in full)
- Inclusion rule: AVSR and lip-reading decoders whose study record names audio-visual speech recognition (349 unique studies matched by pattern on the study record; the target, non-decoders and duplicate records excluded; 321 included: 245 prior, 48 [concurrent], 23 [later], 5 date unresolved); each labelled by whether the recogniser contains a routed mixture-of-experts layer (sparse experts selected per token) and whether experts are grouped by modality. Mentions in related work do not count.
- Used in: [Scalable Frameworks for Real-World Audio-Visual Speech Recognition](../../reviews/scalable-frameworks-for-real-world-audio-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| M3AV: A Multimodal, Multigenre, and Multipurpose Audio-Visual Academic Lecture Dataset | 2024 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization | 2025 |  |
| Robust Audio-Visual Speech Recognition in Noisy Clinical Environments | 2025 |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition | 2014 |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition | 2015 |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) | 2016 |  |
| Lip Reading Sentences in the Wild | 2016 |  |
| arxiv-1611.06986 | 2016 |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) | 2017 |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) | 2017 |  |
| End-to-End Audiovisual Speech Recognition | 2018 |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion | 2018 |  |
| arxiv-1804.11127 | 2018 |  |
| arxiv-1807.07860 | 2018 |  |
| LRS3-TED: a large-scale dataset for visual speech recognition | 2018 |  |
| Deep Audio-Visual Speech Recognition | 2018 |  |
| Deep Audio-Visual Speech Recognition | 2018 |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture | 2018 |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture | 2018 |  |
| arxiv-1810.03414 | 2018 |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild | 2018 |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition | 2018 |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition | 2018 |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition | 2019 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| arxiv-1912.08639 | 2019 |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset | 2020 |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition | 2020 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition | 2020 |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition | 2020 |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition | 2020 |  |
| AV Taris: Online Audio-Visual Speech Recognition | 2020 |  |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 |  |
| Fusing information streams in end-to-end audio-visual speech recognition | 2021 |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments | 2021 |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels | 2021 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| Recent Progress in the CUHK Dysarthric Speech Recognition System | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition | 2022 |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition | 2022 |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition | 2022 |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception | 2022 |  |
| arxiv-2210.13326 | 2022 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2022 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2022 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2022 |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning | 2022 |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning | 2022 |  |
| ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement | 2022 |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset | 2023 |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset | 2023 |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations | 2023 |  |
| Conformers are All You Need for Visual Speech Recognition | 2023 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition | 2023 |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization | 2023 |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment | 2023 |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition | 2023 |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading | 2023 |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder | 2023 |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition | 2023 |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model | 2023 |  |
| Do VSR Models Generalize Beyond LRS3? | 2023 |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition | 2023 |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition | 2023 |  |
| Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models | 2023 |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition | 2024 |  |
| Multichannel AV-wav2vec2: A Framework for Learning Multichannel Multi-Modal Speech Representation | 2024 |  |
| LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition | 2024 |  |
| SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition | 2024 |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation | 2024 |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition | 2024 |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception | 2024 |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer | 2024 |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| arxiv-2407.01034 | 2024 |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition | 2024 |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers | 2024 |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data | 2024 |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition | 2024 |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module | 2024 |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners | 2024 |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners | 2024 |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition | 2024 |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition | 2025 |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition | 2025 |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models | 2025 |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models | 2025 |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition | 2025 |  |
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing | 2025 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs | 2025 |  |
| VALLR: Visual ASR Language Model for Lip Reading | 2025 |  |
| Visual-Aware Speech Recognition for Noisy Scenarios | 2025 |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides | 2025 |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation | 2025 |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization | 2025 |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition | 2025 |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Real-Time Audio-Visual Speech Enhancement Using Pre-trained Visual Representations | 2025 |  |
| AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition | 2025 |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion | 2025 |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio | 2025 |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| From Coarse to Fine: Recursive Audio-Visual Semantic Enhancement for Speech Separation | 2025 |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines | 2025 |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| arxiv-2510.10069 | 2025 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition | 2026 |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening | 2026 |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis | 2026 |  |
| Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Delayed Perceptual Commitment: Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition | 2026 |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| arxiv-2609.10394 | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2026 |  |
| Align Then Reason: A Multimodal Lip-Sync Judge for Dubbing | 2026 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| Discriminative Multi-Modality Speech Recognition | 2020 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Multi-TPC: A Multimodal Dataset for Three-Party Conversations with Speech, Motion, and Gaze | 2026 |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information | 2024 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions | 2014 |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition | 2009 |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing | 2011 |  |
| The Effect of Sound Localization on Auditory-Only and Audiovisual Speech Recognition in a Simulated Multitalker Environment | 2023 |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits | 2024 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition | 2000 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| A Review of Recent Advances on Deep Learning Methods for Audio-Visual Speech Recognition | 2023 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| The self-advantage in visual speech processing enhances audiovisual speech recognition in noise | 2015 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition | 2004 |  |
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild | 2024 |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Can Real-Time Lipreading Improve Speech Recognition? A Systematic Exploration Using Human-Robot Interaction Data | 2025 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| Audio visual speech recognition and segmental master slave HMM | 1997 |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Tackling Missing Modalities in Audio-Visual Representation Learning Using Masked Autoencoders | 2024 |  |
| 3D lip-tracking for audio-visual speech recognition in real applications | 2004 |  |
| Development and testing of new combined visual speech parameterization | 2007 |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition | 2001 |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| isca-gabbay18_interspeech | 2018 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR | 2016 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition | 2001 |  |
| Real-time Outer Lip Contour Tracking for HCI Applications | 2005 |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system | 2000 |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition | 2001 |  |
| DCT-based video features for audio-visual speech recognition | 2002 |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| isca-huang05e_interspeech | 2005 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| isca-huang09b_interspeech | 2009 |  |
| Language-Guided Contrastive Audio-Visual Masked Autoencoder with Automatically Generated Audio | 2025 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| Cross database training of audio-visual hidden Markov models for phone recognition | 2015 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment | 2014 |  |
| isca-kolossa09_avsp | 2009 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Inventory-Based Audio-Visual Speech Enhancement | 2012 |  |
| Effects of Natural Variability in Cross-Modal Temporal Correlations on Audiovisual Speech Recognition Benefit | 2019 |  |
| An Efﬁcient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition | 2023 |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition | 2023 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition | 2025 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition | 2025 |  |
| Exploiting Visual Features using Bayesian Gated Neural Networks for Disordered Speech Recognition | 2019 |  |
| isca-liu19j_interspeech | 2019 |  |
| Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition | 2020 |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion | 2020 |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion | 2020 |  |
| Visual Voice Mail to Text on the iPhone/iPad | 2011 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition | 2001 |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition | 2002 |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR | 2007 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Investigating the Lombard Effect Inﬂuence on End-to-End Audio-Visual Speech Recognition | 2019 |  |
| isca-ma19b_interspeech | 2019 |  |
| Does elderly speech recognition in noise benefit from spectral and visual cues? | 2014 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech | 2025 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech | 2025 |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants | 2026 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition | 1996 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Cross-lingual Data Selection Using Clip-level Acoustic Similarity for Enhancing Low-resource Audiovisual | 2025 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights | 2000 |  |
| PRAV: A Phonetically Rich Audio Visual Corpus | 2017 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Lip segmentation using adaptive color space training | 2008 |  |
| Stream confidence estimation for audio-visual speech recognition | 2000 |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans | 2001 |  |
| Audio-Visual Speech Recognition in Challenging Environments | 2003 |  |
| End-to-end audio-visual speech recognition for overlapping speech | 2021 |  |
| End-to-end audio-visual speech recognition for overlapping speech | 2021 |  |
| End-to-end multi-talker audio-visual ASR using an active speaker attention module | 2022 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| isca-sterpu20_interspeech | 2020 |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription | 2018 |  |
| isca-su18b_interspeech | 2018 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss | 2016 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss | 2016 |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| A French-Spanish Multimodal Speech Communication Corpus Incorporating Acoustic Data, Facial, Hands and Arms Gestures Information | 2018 |  |
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Medium vocabulary continuous audio-visual speech recognition | 2002 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| isca-wu07d_interspeech | 2007 |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party | 2021 |  |
| Speech Pattern Discovery using Audio-Visual Fusion and Canonical Correlation Analysis | 2012 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| AFL-Net: Integrating Audio, Facial, and Lip Modalities with a Two-step Cross-attention for Robust Speaker Recognition | 2024 |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition | 2010 |  |
| isca-zhou21_interspeech | 2021 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |

## avsr-modality-contrastive-decoding

- Table: [`avsr-modality-contrastive-decoding.csv`](avsr-modality-contrastive-decoding.csv) (7345 slot-filled, 349 pattern match, usual design in 234, 6 read in full)
- Inclusion rule: AVSR decoders (systems that output a transcript from audio and video), surveys, datasets, perception, voice-activity, visual-only, separation-only and synthesis studies removed, versions merged by title, every AVSR system the target cites added (AV-HuBERT added on that basis), target excluded; dated by first public month against 2026-08 (arXiv:2608.26213): prior before 2026-02, [concurrent] 2026-02 to 2027-02. Each study is labelled for (a) an inference-time contrast between predictions made with and without the visual stream (contrastive decoding, classifier-free guidance on the visual condition, subtraction of single-stream log-probabilities, negative stream weights) and (b) decode-time stream weights set per frame or token from reliability measures of the posteriors (entropy, dispersion, posterior difference). Boundary: fixed or learned fusion layers, gating inside the encoder, training-time modality dropout and CTC/attention weights do not count; reliability or dynamic weight wording without a stated measure is counted as a mention.
- Used in: [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../../reviews/attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments |  |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |

## avsr-modality-contribution-analysis

- Table: [`avsr-modality-contribution-analysis.csv`](avsr-modality-contribution-analysis.csv) (7345 slot-filled, 51 pattern match, usual design in 4, 4 read in full)
- Inclusion rule: Studies that measure how much a trained audio-visual speech recognizer (talker face or lip video plus audio, text output) relies on each modality, by input attribution (gradients, saliency, Shapley values), inference-time removal, masking or occlusion of one modality in the trained joint model, sweeps of modality weights at inference, attention inspection, or hidden-layer probing. Boundary: comparisons of separately trained audio-only, video-only and audio-visual systems, fusion or training designs whose own gates are not analysed post hoc, visual-only recognizers, enhancement, separation and synthesis, and human perception studies are excluded; versions of one study count once.
- Used in: [Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition](../../reviews/dr-shap-av-decoding-relative-modality-contributions-via-shapley-attribution-in-audio-visual-speech-r/)

| Paper | Year | Evidence |
| --- | --- | --- |
| arxiv-1804.11127 |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Cross-Modal Bottleneck Fusion For Noise Robust Audio-Visual Speech Recognition |  |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2026 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition | 2022 |  |

## avsr-modality-grouped-sparse-experts

- Table: [`avsr-modality-grouped-sparse-experts.csv`](avsr-modality-grouped-sparse-experts.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: AVSR decoders of one filtered population (349 unique AVSR studies by title or record text; the target and 33 surveys, corpora, datasets, benchmarks or perception studies excluded by title, leaving 315), classified by whether the main text uses sparse expert layers (mixture of experts, routed experts), expert groups tied to a modality and a learned router, and by how it weights the two streams (concatenation, cross-attention, reliability or stream weighting, modality dropping); dated against 2025-02. Boundary: a mixture-of-experts keyword match counts as a design only after its passage is read; grant names, related-work mentions and citations of the target are excluded; expert-group models outside speech recognition that the target cites (vision-language V/T-MoE and similar) are named as antecedents, not counted; versions count once.
- Used in: [MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition](../../reviews/mohave-mixture-of-hierarchical-audio-visual-experts-for-robust-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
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
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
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
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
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
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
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
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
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
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| arxiv-2609.10394 |  |  |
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
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan: Implications for Audiovisual Integration | 2016 |  |
| Bluetooth Coupling in Hearing Aids: Effect on Audiovisual Speech Recognition and Quality Rating of Compressed Speech in Older Individuals with Sloping Hearing Loss | 2022 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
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
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Intermodal timing cues for audio-visual speech recognition | 2004 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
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
| Audio visual speech recognition and segmental master slave HMM |  |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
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
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| An agent-based framework for auditory-visual speech investigation | 2005 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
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
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |

## avsr-multi-level-fusion-with-cross-level-memory

- Table: [`avsr-multi-level-fusion-with-cross-level-memory.csv`](avsr-multi-level-fusion-with-cross-level-memory.csv) (7345 slot-filled, 349 pattern match, usual design in 228, 7 read in full)
- Inclusion rule: AVSR decoders (audio plus lip or face video, recognising text) whose record names audio-visual speech recognition, with surveys, datasets without a decoder, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed; versions merged by real title; target excluded; dated against 2026-08 (Information 17(8):756, published 6 August 2026): prior before 2026-02, [concurrent] 2026-02 to 2027-02, year-only 2026 date unresolved. Each study labelled from main-text keyword matches read at the matching passage: multi-level cross-modal fusion (audio and visual streams exchange information at two or more encoder or decoder depths) and cross-level memory (a fusion level attends over, or is densely connected to, the stored outputs of all earlier fusion levels). Boundary: fusion at a single point after the encoders, decision or score fusion, densely connected networks inside one modality, memory banks of visemes or phonemes, related-work mentions and reference entries do not count.
- Used in: [Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention](../../reviews/developing-a-kazakh-audio-visual-multimodal-speech-recognition-model-based-on-hierarchical-and-cross/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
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
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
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
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition |  |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization |  |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning |  |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset |  |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset |  |  |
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
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization |  |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2026 |  |
| Cocktail-Party Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition |  |  |
| AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion |  |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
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
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning |  |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2025 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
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
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR | 2016 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| isca-karpov10 |  |  |
| isca-kolossa09_avsp |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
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
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| End-to-end audio-visual speech recognition for overlapping speech | 2021 |  |
| End-to-end multi-talker audio-visual ASR using an active speaker attention module | 2022 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription | 2018 |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss | 2016 |  |
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| AFL-Net: Integrating Audio, Facial, and Lip Modalities with a Two-step Cross-attention for Robust Speaker Recognition | 2024 |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition | 2010 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Relationships Between Hearing Status, Cognitive Abilities, and Reliance on Visual and Contextual Cues | 2024 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |
| An Analysis of Speech Enhancement and Recognition Losses in Limited Resources Multi-Talker | 2019 |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Trans | 2022 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels | 2023 |  |
| AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| AISHELL6-WHISPER: A Chinese Mandarin Audio-Visual Whisper Speech Dataset with Speech Recog | 2025 |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Lan | 2025 |  |
| AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR | 2023 |  |
| Discriminative Multi-modality Speech Recognition | 2020 |  |
| Audio-visual speech recognition using deep learning | 2014 |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars | 2022 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Tackling Missing Modalities in Audio-Visual Representation Learning Using Masked Autoencod | 2024 |  |
| Audio-Visual Speech Fragment Decoding | 2007 |  |
| 3D Lip-tracking for Audio-Visual Speech Recognition in Real Applications | 2004 |  |
| Development and Testing of New Combined Visual Speech Parameterization | 2007 |  |
| Audio-visual speech enhancement with AVCDCN (audio-visual codebook dependent cepstral norm | 2002 |  |
| Effects of Image Distortions on Audio-Visual Speech Recognition | 2003 |  |
| Improving Audio-Visual Speech Recognition with an Infrared Headset | 2003 |  |
| Discriminatively Trained Features Using fMPE for Multi-Stream Audio-Visual Speech Recognit | 2005 |  |
| AVICAR: audio-visual speech corpus in a car environment | 2004 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| AudioVisual Speech Recognition Using Motion Based Lipreading | 2004 |  |
| Feature Based Representation for Audio-Visual Speech Recognition | 1999 |  |
| Space-time audio-visual speech recognition with multiple multi-class probabilistic Support | 2009 |  |
| Automatic speechreading of impaired speech | 2001 |  |
| Audio-Visual Speech Recognition in the Presence of a Competing Speaker | 2006 |  |
| A System for Audio-Visual Speech Recognition | 2005 |  |
| Evaluation of Real-time Audio-Visual Speech Recognition | 2010 |  |
| Audio-visual interaction in sparse representation features for noise robust audio-visual s | 2013 |  |
| CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition | 2010 |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs | 2015 |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party | 2021 |  |
| Audio-Visual Speech Recognition System for a Robot | 2010 |  |
| Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images | 2003 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Reco | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptati | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| The AUVIS System for the CHiME-9 Multi-Modal Context-Aware Recognition (MCoRec) Challenge | 2026 |  |

## avsr-noise-condition-specific-parameter-sets

- Table: [`avsr-noise-condition-specific-parameter-sets.csv`](avsr-noise-condition-specific-parameter-sets.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: The same 314-study AVSR population (173 prior), labelled from every main-text passage that matches condition-specific parameter sets or condition estimation (noise-, SNR-, condition- or environment-specific models, adapters or experts; SNR estimation; noise classifiers; mixture of experts; adapters, LoRA or parameter-efficient modules): does the recogniser hold several parameter sets for different acoustic conditions and pick one at test time from an estimate of the condition. Boundary: an SNR estimate that only sets a stream weight is stream weighting, not selection; experts routed per token inside one model are named separately; related-work mentions and grant names are excluded; versions count once. Recall check: main text of the 4,703 studies outside the population first public before 2024-08, same terms.
- Used in: [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../../reviews/adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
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
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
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
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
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
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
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
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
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
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| arxiv-2609.10394 |  |  |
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
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan: Implications for Audiovisual Integration | 2016 |  |
| Bluetooth Coupling in Hearing Aids: Effect on Audiovisual Speech Recognition and Quality Rating of Compressed Speech in Older Individuals with Sloping Hearing Loss | 2022 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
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
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Intermodal timing cues for audio-visual speech recognition | 2004 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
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
| Audio visual speech recognition and segmental master slave HMM |  |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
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
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| An agent-based framework for auditory-visual speech investigation | 2005 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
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
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |

## avsr-posterior-level-fusion-network

- Table: [`avsr-posterior-level-fusion-network.csv`](avsr-posterior-level-fusion-network.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Audio-visual speech recognizers (systems that output words, characters or phones from audio plus video and report an error rate), merged by real title, plus every audio-visual recognizer the target cites; classified by how streams are combined at decision level: no reliability-guided decision fusion; time-varying stream weights from reliability measures combined log-linearly; a trained network that maps per-stream state posteriors (and reliability measures) to fused posteriors. Boundary: perception studies, corpora without a recognizer, visual-only lip reading and enhancement-only systems are excluded; fixed or oracle weights count as no reliability-guided fusion; representation-level fusion of encoder outputs (concatenation, attention, recurrent fusion layers) counts as no fusion network over stream posteriors.
- Used in: [Large-vocabulary Audio-visual Speech Recognition in Noisy Environments](../../reviews/large-vocabulary-audio-visual-speech-recognition-in-noisy-environments/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition |  |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| M3AV: A Multimodal, Multigenre, and Multipurpose Audio-Visual Academic Lecture Dataset |  |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords |  |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization |  |  |
| Robust Audio-Visual Speech Recognition in Noisy Clinical Environments |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild |  |  |
| arxiv-1611.06986 |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| End-to-End Audiovisual Speech Recognition |  |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion |  |  |
| arxiv-1804.11127 |  |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset |  |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition |  |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech |  |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition |  |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| AV Taris: Online Audio-Visual Speech Recognition |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers |  |  |
| Fusing information streams in end-to-end audio-visual speech recognition |  |  |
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
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation |  |  |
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
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder |  |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| Do VSR Models Generalize Beyond LRS3? |  |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition |  |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition |  |  |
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
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge |  |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization |  |  |
| arxiv-2407.01034 |  |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts |  |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition |  |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs |  |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization |  |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling |  |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge |  |  |
| Cocktail-Party Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition |  |  |
| Real-Time Audio-Visual Speech Enhancement Using Pre-trained Visual Representations |  |  |
| AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion |  |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition |  |  |
| From Coarse to Fine: Recursive Audio-Visual Semantic Enhancement for Speech Separation |  |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines |  |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition |  |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs |  |  |
| arxiv-2510.10069 |  |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations |  |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening |  |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition |  |  |
| SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis |  |  |
| Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition |  |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning |  |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition |  |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning |  |  |
| Delayed Perceptual Commitment: Representation Readiness in Stage-wise Audio-Visual Learning |  |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? |  |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition |  |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation |  |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR |  |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition |  |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios |  |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition |  |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware |  |  |
| AVSRBench: A Multi-Condition AVSR Benchmark |  |  |
| arxiv-2609.10394 |  |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition |  |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS |  |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition |  |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation |  |  |
| Align Then Reason: A Multimodal Lip-Sync Judge for Dubbing |  |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition |  |  |
| Discriminative Multi-Modality Speech Recognition |  |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations |  |  |
| An audio-visual corpus for multimodal automatic speech recognition |  |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition |  |  |
| Multi-TPC: A Multimodal Dataset for Three-Party Conversations with Speech, Motion, and Gaze |  |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information |  |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition |  |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions |  |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition |  |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing |  |  |
| The Effect of Sound Localization on Auditory-Only and Audiovisual Speech Recognition in a Simulated Multitalker Environment |  |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits |  |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning |  |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network |  |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion |  |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition |  |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition |  |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment |  |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT |  |  |
| A Review of Recent Advances on Deep Learning Methods for Audio-Visual Speech Recognition |  |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications |  |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild |  |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy |  |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech |  |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices |  |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System |  |  |
| Multipose Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect |  |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition |  |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? |  |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project |  |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild |  |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition |  |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired |  |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition |  |  |
| Can Real-Time Lipreading Improve Speech Recognition? A Systematic Exploration Using Human-Robot Interaction Data |  |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition |  |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models |  |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition |  |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition |  |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments |  |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis |  |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition |  |  |
| Tackling Missing Modalities in Audio-Visual Representation Learning Using Masked Autoencoders |  |  |
| Development and testing of new combined visual speech parameterization |  |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition |  |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database |  |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition |  |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features |  |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR |  |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system |  |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition |  |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition |  |  |
| Language-Guided Contrastive Audio-Visual Masked Autoencoder with Automatically Generated Audio |  |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition |  |  |
| Cross database training of audio-visual hidden Markov models for phone recognition |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition |  |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment |  |  |
| isca-kolossa09_avsp |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data |  |  |
| An Efﬁcient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages |  |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition |  |  |
| Exploiting Visual Features using Bayesian Gated Neural Networks for Disordered Speech Recognition |  |  |
| Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition |  |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion |  |  |
| Visual Voice Mail to Text on the iPhone/iPad |  |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR |  |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge |  |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech |  |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants |  |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition |  |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Cross-lingual Data Selection Using Clip-level Acoustic Similarity for Enhancing Low-resource Audiovisual |  |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? |  |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge |  |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| End-to-end audio-visual speech recognition for overlapping speech |  |  |
| End-to-end multi-talker audio-visual ASR using an active speaker attention module |  |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR |  |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition |  |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors |  |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription |  |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge |  |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss |  |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection |  |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION |  |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party |  |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation |  |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction |  |  |
| AFL-Net: Integrating Audio, Facial, and Lip Modalities with a Two-step Cross-attention for Robust Speaker Recognition |  |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition |  |  |
| isca-zhou21_interspeech |  |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition |  |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention |  |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms |  |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition |  |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition |  |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) |  |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES |  |  |
| Meutzner et al., Improving audio-visual speech recognition using deep neural networks with dynamic stream reliability estimates, ICASSP 2017 |  |  |
| Gurban et al., Dynamic modality weighting for multi-stream HMMs in audio-visual speech recognition, ICMI 2008 |  |  |
| Abdelaziz, Zeiler and Kolossa, Learning dynamic stream weights for coupled-HMM-based audio-visual speech recognition, IEEE/ACM TASLP 2015 |  |  |
| Heckmann, Berthommier and Kroschel, Noise adaptive stream weighting in audio-visual speech recognition, EURASIP JASP 2002 |  |  |
| Luettin, Potamianos and Neti, Asynchronous stream modeling for large vocabulary audio-visual speech recognition, ICASSP 2001 |  |  |
| Nefian et al., Dynamic Bayesian networks for audio-visual speech recognition, EURASIP JASP 2002 |  |  |
| Receveur, Weiss and Fingscheidt, Turbo automatic speech recognition, IEEE/ACM TASLP 2016 |  |  |

## avsr-reliability-and-synchrony-gated-fusion

- Table: [`avsr-reliability-and-synchrony-gated-fusion.csv`](avsr-reliability-and-synchrony-gated-fusion.csv) (7345 slot-filled, 349 pattern match, usual design in 142, 5 read in full)
- Inclusion rule: AVSR recognisers among the studies whose record names audio-visual speech recognition, merged by title, dated against 2026-06 (prior before 2025-12; [concurrent] 2025-12 to 2026-12), classified by the fusion design the main text names: feature concatenation, cross-modal attention, per-frame or per-token reliability weighting of a stream, fusion regulated by an audio-visual synchrony estimate, and Flamingo-style gated cross-attention into a Whisper decoder. Boundary: studies with no error-rate or accuracy result and reviews are excluded; concatenation and cross-attention are mention counts (upper bounds); reliability weighting, synchrony regulation and gated cross-attention are counted as designs after reading each keyword match at its passage.
- Used in: [M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition](../../reviews/m2s-avsr-modality-aware-multi-view-self-supervised-representation-for-robust-audio-visual-speech-rec/)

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
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion |  |  |
| arxiv-1804.11127 |  |  |
| arxiv-1807.07860 |  |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild | 2018 |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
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
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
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
| Speech recognition using an english multimodal corpus with integrated image and depth information | 2024 |  |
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
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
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
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2025 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition | 2004 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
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
| 3D lip-tracking for audio-visual speech recognition in real applications | 2004 |  |
| Development and testing of new combined visual speech parameterization | 2007 |  |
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
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Cross database training of audio-visual hidden Markov models for phone recognition | 2015 |  |
| Incorporating visual information for spoken term detection | 2015 |  |
| isca-karpov10 |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment | 2014 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| isca-kolossa09_avsp |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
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
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment? | 2011 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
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
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio- Visual Speech Recognition | 2007 |  |
| isca-wu07d_interspeech |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party | 2021 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| AFL-Net: Integrating Audio, Facial, and Lip Modalities with a Two-step Cross-attention for Robust Speaker Recognition | 2024 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Audio-Visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| isca-zhou21_interspeech |  |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| Dynamical predictive coding with reservoir computing performs noise-robust multi-sensory speech recognition | 2024 |  |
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
| Audiovisual Speech Recognition With a Cochlear Implant and Increased Perceptual and Cognitive Demands | 2020 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |

## avsr-sampled-hypothesis-voting

- Table: [`avsr-sampled-hypothesis-voting.csv`](avsr-sampled-hypothesis-voting.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: AVSR decoders of the shared lip-reading/AVSR population (decoder rule of the published LRS2 overlapped-speech review: surveys, editorials, perception, sign-language, voice-activity, visual-only, separation-only and synthesis studies removed; versions merged by title; target excluded), dated by first public month against 2026-07: prior before 2026-01, [concurrent] 2026-01 to 2026-12. 273 unique studies: prior 231, [concurrent] 38, date unresolved 4 (year 2026 only). Classified by how a system turns several hypotheses into one transcript at test time: sampling one stochastic model several times (Monte Carlo dropout or weight sampling) and selecting among the samples, or combining the outputs of separately built recognisers (ROVER, majority voting, system combination). Boundary: Monte Carlo sampling used only in training, ROVER cited or reported for other teams, and length normalisation by vote are excluded; N-best rescoring of one beam is not counted.
- Used in: [UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition](../../reviews/ubg-net-an-uncertainty-aware-bayesian-gating-network-for-robust-audio-visual-speech-recognition/)

## avsr-stream-fusion-and-weighting

- Table: [`avsr-stream-fusion-and-weighting.csv`](avsr-stream-fusion-and-weighting.csv) (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- Inclusion rule: The same 349-study AVSR population, classified by the fusion design its full text names: multi-stream or coupled HMMs with stream weights, automatic, adaptive or discriminatively trained stream weights, feature-level concatenation, and deep multimodal (bimodal network) fusion. Boundary: a study counts under every design its text names, related-work mentions included (upper bound); versions count once by key; the target is excluded; dated against 2014-12.
- Used in: [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../../reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/), [Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition](../../reviews/attention-guided-audio-visual-fusion-model-for-noise-robust-speech-recognition/), [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../../reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/), [Audio-visual speech recognition using deep learning](../../reviews/audio-visual-speech-recognition-using-deep-learning/), [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../../reviews/cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/), [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../../reviews/deep-multimodal-learning-for-audio-visual-speech-recognition/), [DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs](../../reviews/doublehelix-structured-cross-modal-fusion-for-audio-visual-speech-recognition-with-llms/), [Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR](../../reviews/dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr/), [How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition](../../reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition/), [Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion](../../reviews/improving-noise-robust-audio-visual-speech-recognition-via-router-gated-cross-modal-feature-fusion/), [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../../reviews/integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/), [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../../reviews/investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/), [Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition](../../reviews/learning-video-temporal-dynamics-with-cross-modal-attention-for-robust-audio-visual-speech-recogniti/), [Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning](../../reviews/leveraging-modality-specific-representations-for-audio-visual-speech-recognition-via-reinforcement-l/), [MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition](../../reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition/), [Modality Attention for End-to-End Audio-visual Speech Recognition](../../reviews/modality-attention-for-end-to-end-audio-visual-speech-recognition/), [Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions](../../reviews/robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions/), [Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion](../../reviews/robust-audio-visual-speech-recognition-using-noise-resilient-attention-and-dynamic-feature-fusion/), [Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement](../../reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid/), [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../../reviews/visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/), [Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring](../../reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling/), [Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation](../../reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr/)

## avsr-time-resolved-modality-reliability

- Table: [`avsr-time-resolved-modality-reliability.csv`](avsr-time-resolved-modality-reliability.csv) (7345 slot-filled, 349 pattern match, usual design in 217, 3 read in full)
- Inclusion rule: Same AVSR decoder population as the M07 topic (target and non-decoders excluded), labelled by whether the system estimates the reliability of each stream over time at use time and uses it to guide fusion (confidence or reliability measures, reliability scores, dynamic stream weights driven by such measures), and whether that estimate is passed to an LLM as text. Boundary: fixed or oracle stream weights set from known SNR do not count; related-work mentions do not count; dated against 2025-10.
- Used in: [Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses](../../reviews/two-heads-are-better-than-one-audio-visual-speech-error-correction-with-dual-hypotheses/)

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
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition |  |  |
| arxiv-2510.10069 | 2026 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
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
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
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
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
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
| Multi-TPC: A Multimodal Dataset for Three-Party Conversations with Speech, Motion, and Gaze | 2026 |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information | 2024 |  |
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
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| A Review of Recent Advances on Deep Learning Methods for Audio-Visual Speech Recognition | 2023 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| The self-advantage in visual speech processing enhances audiovisual speech recognition in noise | 2015 |  |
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
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment | 2014 |  |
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
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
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
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |

## avsr-uncertainty-driven-fusion

- Table: [`avsr-uncertainty-driven-fusion.csv`](avsr-uncertainty-driven-fusion.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: AVSR decoders of the shared lip-reading/AVSR population (decoder rule of the published LRS2 overlapped-speech review: surveys, editorials, perception, sign-language, voice-activity, visual-only, separation-only and synthesis studies removed; versions merged by title; target excluded), dated by first public month against 2026-07: prior before 2026-01, [concurrent] 2026-01 to 2026-12. 273 unique studies: prior 231, [concurrent] 38, date unresolved 4 (year 2026 only). Classified by the fusion design the text names: reliability or dynamic stream weights, gated fusion, fusion driven by estimated feature or observation uncertainty (uncertainty compensation, missing-data likelihoods, uncertainty-aware fusion weights), a Bayesian posterior over fusion or gating weights, and learned per-frame mean and variance of the fused features. Boundary: uncertainty and Bayesian hits decided one by one (design used / mention or reference only); dynamic Bayesian network (graphical model) mentions are not a weight posterior; reliability and gating counts are mentions.
- Used in: [UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition](../../reviews/ubg-net-an-uncertainty-aware-bayesian-gating-network-for-robust-audio-visual-speech-recognition/)

## brain-region-grouped-multi-view-encoder

- Table: [`brain-region-grouped-multi-view-encoder.csv`](brain-region-grouped-multi-view-encoder.csv) (7345 slot-filled, 688 pattern match, usual design in 32, 2 read in full)
- Inclusion rule: The brain-signal language-decoder population of the published brain-text tables (any recording modality; multi-word language output; versions merged). Design compared: whether channels or electrodes are grouped by scalp or cortical region and encoded by separate region-specific encoders whose outputs are fused, versus one encoder over all channels. Boundary: channel selection or attention weights over a single encoder do not count; separate encoders per recording modality do not count. prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv v1); [later] after 2024-11.
- Used in: [EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer](../../reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer/), [Language Reconstruction with Brain Predictive Coding from fMRI Data](../../reviews/language-reconstruction-with-brain-predictive-coding-from-fmri-data/)

## brain-to-text-benchmark-decoder

- Table: [`brain-to-text-benchmark-decoder.csv`](brain-to-text-benchmark-decoder.csv) (7345 slot-filled, 19 pattern match, usual design in 15, 7 read in full)
- Inclusion rule: Text decoders (sentence output) from intracortical attempted-speech recordings of the Brain-to-Text benchmark participants: the '24 T12 data (Willett 2023) and the '25 T15 data (Card 2024), any decoder design, online or offline. Excluded: voice synthesis and cursor control from the same recordings, reviews, and studies matched only by full text that do not use the benchmark recordings. Versions of one study count once. Timing by first-public month against the target (2026-11): prior before 2026-05, [concurrent] 2026-05 to 2027-05. Design compared: how the decoder turns neural features into text: phoneme CTC encoder with n-gram or WFST decoding (usually followed by external LLM rescoring or merging), a single end-to-end language-model decoder, or several specialist decoders combined by an arbiter. Novelty check: full-text pattern for multi-agent, arbiter or latent-message decoding, any signal.
- Used in: [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/), [MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding](../../reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding/)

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
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |

## brain-to-text-benchmark-encoder-architecture

- Table: [`brain-to-text-benchmark-encoder-architecture.csv`](brain-to-text-benchmark-encoder-architecture.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 hidden-label holdouts, or the benchmark baseline scored there, first public before 2025-01; reviews, non-invasive, synthesis-only and analysis papers are excluded, and competition descriptions except for decoders they train and score themselves (the organisers' 8.00% model); versions of one study count once. Timing by first-public month against the target (arXiv v1, 2025-07): prior before 2025-01, [concurrent] 2025-01 to 2026-01, [later] after 2026-01. Design compared: the neural encoder: recurrent (GRU or LSTM) or Transformer, causal or bidirectional, overlapping or non-overlapping input windows. Transformers tried and reported as worse inside an included study count as tried, not used.
- Used in: [Time-masked transformers with lightweight test-time adaptation for neural speech decoding](../../reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |

## causal-closed-loop-speech-synthesis

- Table: [`causal-closed-loop-speech-synthesis.csv`](causal-closed-loop-speech-synthesis.csv) (7345 slot-filled, 87 pattern match, usual design in 24, 3 read in full)
- Inclusion rule: Studies that synthesize speech acoustics from a non-acoustic signal (neural, EMG, articulography, ultrasound, video) online, in real time, with the audio played back to the user while or right after they speak. Boundary: include formant or vocoder synthesis of vowels, words or sentences, and offline studies only when they simulate causal frame-level inference; exclude offline acausal reconstruction, text decoding read out by TTS, and conversion from acoustic input; count versions once.
- Used in: [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../../reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis/), [An instantaneous voice-synthesis neuroprosthesis](../../reviews/an-instantaneous-voice-synthesis-neuroprosthesis/), [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../../reviews/brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/), [Online speech synthesis using a chronically implanted brain–computer interface in an individual with ALS](../../reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with/), [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../../reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/), [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../../reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/), [Towards Closed-Loop Speech Synthesis From Stereotactic EEG: A Unit Selection Approach](../../reviews/towards-closed-loop-speech-synthesis-from-stereotactic-eeg-a-unit-selection-approach/)

## chronic-ecog-discrete-speech-classifier

- Table: [`chronic-ecog-discrete-speech-classifier.csv`](chronic-ecog-discrete-speech-classifier.csv) (7345 slot-filled, 69 pattern match, usual design in 5, 3 read in full)
- Inclusion rule: Classifiers of discrete speech units (words, syllables, commands, letters) decoded from chronically implanted ECoG in people with paralysis, first public before 2025-09 (target 2026-03; [concurrent] 2025-09 to 2026-09); versions merged by title. Excluded: intracortical and sEEG decoders, epilepsy-monitoring ECoG, continuous synthesis and speech detection, non-invasive signals, reviews and neuroscience analyses. Classified by classifier family (neural network vs linear or nearest-neighbour). Result compared: 12-class accuracy on the CortiCom 12-syllable overt repetition task on held-out later days.
- Used in: [Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study](../../reviews/stable-speech-bci-performance-during-slow-progression-of-als-a-longitudinal-ecog-study/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Stability of ECoG high gamma signals during speech and implications for a speech BCI system in an individual with ALS: a year-long longitudinal study | 2024 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Stability of ECoG high gamma signals during speech and implications for a speech BCI system in an individual with ALS: a year-long longitudinal study | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages | 2024 |  |

## closed-loop-intracranial-speech-decoder-ensembling

- Table: [`closed-loop-intracranial-speech-decoder-ensembling.csv`](closed-loop-intracranial-speech-decoder-ensembling.csv) (7345 slot-filled, 134 pattern match, usual design in 14, 10 read in full)
- Inclusion rule: Intracranial (ECoG, sEEG, intracortical) speech decoders that ran online or closed loop during the experiment and output speech units, words, phrases, sentences or synthesized speech, first public before 2025-12; labelled by how many independently trained decoders produce the online output (one decoder vs an ensemble combined at test time) and by output type (closed set vs open-vocabulary sentences). Excluded: offline-only decoders, listening-only studies, cursor control, speech detection without content, non-speech BCIs, reviews and datasets; versions and further reports of one study merged. Candidates were labelled at the methods passage that describes the online decoder; ensemble keywords (ensembl*, independently trained, model averaging, ROVER, merger) were checked in every included study. prior = first public before 2025-12; [concurrent] 2025-12 to 2026-12.
- Used in: [Neural decoding of speech using deep neural ensembles](../../reviews/neural-decoding-of-speech-using-deep-neural-ensembles/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| doi-10.1038-s41586-025-09127-3 |  |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| An accurate and rapidly calibrating speech neuroprosthesis | 2024 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Representation of verbal thought in motor cortex and implications for speech neuroprostheses | 2024 |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| doi-10.1101-2025.04.24.25326368 |  |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| An instantaneous voice-synthesis neuroprosthesis | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages | 2024 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control |  |  |

## closed-vocabulary-word-classification

- Table: [`closed-vocabulary-word-classification.csv`](closed-vocabulary-word-classification.csv) (7345 slot-filled, 360 pattern match, usual design in 82, 2 read in full)
- Inclusion rule: Studies that decode words or utterances from non-acoustic signals (neural, EMG, articulatory, video) by classifying each detected segment into a closed set of at most a few hundred words or utterances, with or without a language-model or context prior over the sequence. Boundary: open-vocabulary phoneme or character decoders are excluded unless they also report a closed-set word test; acoustic-only ASR is excluded.
- Used in: [Decoding lip language using triboelectric sensors with deep learning](../../reviews/decoding-lip-language-using-triboelectric-sensors-with-deep-learning/), [Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface](../../reviews/knowledge-distilled-ensemble-model-for-semg-based-silent-speech-interface/), [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../../reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/), [Real-time decoding of question-and-answer speech dialogue using human cortical activity](../../reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity/), [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../../reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/), [Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces](../../reviews/ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in/), [Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones](../../reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho/)

## cmlr-lipreading-decoder-future-token-prediction

- Table: [`cmlr-lipreading-decoder-future-token-prediction.csv`](cmlr-lipreading-decoder-future-token-prediction.csv) (7345 slot-filled, 20 pattern match, usual design in 12, 4 read in full)
- Inclusion rule: Lip-reading decoders that report a character error rate on the CMLR test set (the population of the M12 topic table, re-dated to 2026-09: prior before 2026-03), each prior decoder with source text labelled by its output scheme (attention decoder emitting one token per step; hybrid CTC/attention; CTC recognizer on reconstructed audio) and by whether it trains heads predicting tokens beyond the next one. Cited CMLR decoders with no source text are listed as unclassified. Absence check: whole-collection keyword search for multi-token or future-token prediction, plus a near-synonym check (non-autoregressive, parallel or speculative decoding, future context, right-to-left or bidirectional decoding, mask-predict) read at the matching passage for lip-reading and audio-visual studies. Excluded: CMLR mentions without a CMLR result, surveys, toolkits, other languages.
- Used in: [CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading](../../reviews/cmtd-cascaded-multi-token-disambiguation-model-for-lip-reading/)

## cnn-recurrent-hybrid-imagined-speech-eeg

- Table: [`cnn-recurrent-hybrid-imagined-speech-eeg.csv`](cnn-recurrent-hybrid-imagined-speech-eeg.csv) (7345 slot-filled, 167 pattern match, usual design in 33, 8 read in full)
- Inclusion rule: Decoders that classify imagined, covert or inner speech from scalp EEG into a closed set of words, phrases, syllables or commands, first public before the target's concurrent window (2024-05); design compared is the decoder: a CNN feature extractor followed by a recurrent layer (LSTM, GRU, BiLSTM), versus CNN-only, recurrent-only or hand-crafted features with a shallow classifier; and whether the input is a sequence of scalp topographic maps. Boundary: reviews, synthetic data, fMRI-only 3D CNNs and designs named only in related work or the reference list do not count; topographic maps used only for visualization do not count as input; versions once.
- Used in: [Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features](../../reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach/), [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../../reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/), [Inner speech recognition through electroencephalographic signals](../../reviews/inner-speech-recognition-through-electroencephalographic-signals/), [Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification](../../reviews/silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts | 2019 |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning | 2019 |  |
| Analysis of EEG frequency bands for Envisioned Speech Recognition | 2022 |  |

## contactless-sensing-word-recognition-front-end

- Table: [`contactless-sensing-word-recognition-front-end.csv`](contactless-sensing-word-recognition-front-end.csv) (7345 slot-filled, 49 pattern match, usual design in 8, 7 read in full)
- Inclusion rule: Include decoders that recognise speech units (words, commands, phrases, sentences, syllables or phonemes) from radio sensing (impulse or continuous-wave radar, mmWave, Wi-Fi, RFID backscatter, microwave) or active acoustic sensing (ultrasonic Doppler, inaudible echoes) of articulator motion, silent or voiced, with the sensor contactless, worn or skin-attached (marked per study). Boundary: recovery of the acoustic waveform from throat or wall vibration, speech synthesis without recognition, voice activity or mouth-state detection, authentication, physical modelling, reviews and recordings without an evaluated recognizer are excluded; versions of one study are merged by title and count once; studies the target cites that are absent from the collection are included and counted as having no source text; timing against the target's first public month 2025-09: prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after 2026-03.
- Used in: [IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks](../../reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol/)

| Paper | Year | Evidence |
| --- | --- | --- |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  |  |
| A large-scale multimodal dataset of human speech recognition |  |  |
| IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases |  |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces |  |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis | 2023 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar |  |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases | 2023 |  |
| HPSpeech: Silent Speech Interface for Commodity Headphones |  |  |
| M2SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces |  |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar |  |  |
| A user-friendly headset for radar-based silent speech recognition | 2022 |  |
| A User-Friendly Headset for Radar-Based Silent Speech Recognition |  |  |
| RaSSpeR: Radar-based Silent Speech Recognition | 2021 |  |
| RaSSpeR: Radar-based Silent Speech Recognition |  |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interface | 2025 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces |  |  |
| Evaluation of different antenna types and positions in a stepped frequency continuous-wave radar for silent speech recognition | 2022 |  |
| Evaluation of Different Antenna Types and Positions in a Stepped Frequency Continuous-Wave Radar-Based Silent Speech Interface |  |  |
| SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces | 2026 |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis | 2023 |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis | 2023 |  |
| Microwave Speech Recognizer Empowered by a Programmable Metasurface | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| A large-scale Wi-Fi channel state information dataset for contactless human speech recognition | 2026 |  |
| Towards contactless silent speech recognition based on detection of active and visible articulators using IR-UWB radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar | 2022 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar | 2022 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar |  |  |
| Multimodal Speech Recognition with Ultrasonic Sensors |  |  |
| Enhancing Multimodal Silent Speech Interfaces with Feature Selection |  |  |
| Word Error Rate Comparison between Single and Double Radar Solutions for Silent Speech Recognition |  |  |
| SoundLip: Enabling Word and Sentence-level Lip Interaction for Smart Devices |  |  |
| mSilent: Towards General Corpus Silent Speech Recognition Using COTS mmWave Radar |  |  |
| TWLip: Exploring Through-Wall Word-Level Lip Reading Based on Coherent SISO Radar |  |  |
| TWLip-Seq: A Novel Through-Wall Lip-Reading Approach via Sequence-to-Sequence Models and 4-D Radar |  |  |

## covariance-tangent-space-features-imagined-speech-eeg

- Table: [`covariance-tangent-space-features-imagined-speech-eeg.csv`](covariance-tangent-space-features-imagined-speech-eeg.csv) (7345 slot-filled, 167 pattern match, usual design in 6, 3 read in full)
- Inclusion rule: Studies that classify imagined, covert or inner speech from scalp EEG (ledger pattern, same population as the published M06 imagined-speech-eeg-word-classification table). Design compared: trial covariance matrices used as features on the SPD/Riemannian manifold or in tangent space (Riemannian/tangent-space terms in the body text), versus other features; the classifier (RVM) is tallied separately. Boundary: a Riemannian term used only for artifact detection, only in related work, or in a review counts as a pattern match but cannot be a deciding prior; covariance used only inside CSP is CSP, not a covariance feature; versions count once; motor-imagery-only BCI studies are outside the population.
- Used in: [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../../reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/), [Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features](../../reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features/), [SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning](../../reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning/)

## covert-speech-oscillatory-band-analysis

- Table: [`covert-speech-oscillatory-band-analysis.csv`](covert-speech-oscillatory-band-analysis.csv) (7345 slot-filled, 202 pattern match, usual design in 5, 4 read in full)
- Inclusion rule: Ledger pattern as for M04 (202 unique studies, all years). Population: the same 30 priors and 21 [concurrent] studies. Design of interest: band-resolved oscillatory analysis of covert speech (band power, ERSP, frequency tagging, coupling), phase-amplitude coupling, and cross-task coupling between a perception and a covert condition. Boundary: band-pass filtering or band features used only as classifier input count as feature design (word-classification topic), not as oscillatory analysis; versions count once.
- Used in: [A comparison of oscillatory characteristics in covert speech and speech perception](../../reviews/a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/)

## ctc-vs-attention

- Table: [`ctc-vs-attention.csv`](ctc-vs-attention.csv) (7345 slot-filled, 114 pattern match, usual design in 79, 42 read in full)
- Inclusion rule: Include studies that train, on the same input front end (visual, biosignal, or audio-visual), both a decoder trained with CTC and an attention/sequence-to-sequence decoder (seq2seq or Transformer decoder) and compare the results side by side. Boundary: exclude those that use only the CTC-attention combination (hybrid) with no result for either alone. Exclude comparisons that only list numbers from other papers. Audio-only ASR is out of scope. Count different versions of the same study as one item.
- Used in: [Deep Audio-Visual Speech Recognition](../../reviews/deep-audio-visual-speech-recognition/), [Deep Lip Reading: a comparison of models and an online application](../../reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application/), [End-to-End Silent Speech Recognition with Acoustic Sensing](../../reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Deep Lip Reading: a comparison of models and an online application |  | §3.3, Table 1 |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 | §2 |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  | §4.4, Fig. 4(c) |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  | §4.4, Fig. 4(c) |

## cued-speech-pose-feature-representation

- Table: [`cued-speech-pose-feature-representation.csv`](cued-speech-pose-feature-representation.csv) (7345 slot-filled, 44 pattern match, usual design in 12, 3 read in full)
- Inclusion rule: Systems classified by the pose representation they feed the recogniser: no multi-joint pose features (hand position alone does not count); 2D or 3D landmark coordinates; joint-rotation parameters from a body or hand model. Population: automatic cued speech recognition systems (hand cues, lips or both, from video to phonemes, syllables or words) first public before 2025-02; cue synthesis, perception and neuroimaging studies, temporal segmentation without recognition and system definitions are excluded; versions count once; first public within six months of 2025-08 is concurrent.
- Used in: [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../../reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition |  |  |
| Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition | 2021 |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| Multistream neural architectures for cued-speech recognition using a pre-trained visual feature extractor and constrained CTC decoding |  |  |
| Cross-Modal Mutual Learning for Cued Speech Recognition | 2022 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus |  |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding |  |  |
| Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| Automatic Recognition of Gesture Identity and Onset of Cued-Speech | 2023 |  |
| AUTOMATIC RECOGNITION OF GESTURE IDENTITY AND ONSET OF CUED-SPEECH | 2024 |  |
| isca-aboutabit06_interspeech |  |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus | 2023 |  |
| Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects | 2009 |  |
| isca-heracleous09_interspeech |  |  |
| Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach | 2018 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and transformers | 2023 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding | 2023 |  |

## cued-speech-visual-input-region

- Table: [`cued-speech-visual-input-region.csv`](cued-speech-visual-input-region.csv) (7345 slot-filled, 44 pattern match, usual design in 15, 6 read in full)
- Inclusion rule: Systems classified by the visual region their streams read: lip contours or marker parameters; lip and/or hand ROI crops; landmark coordinates of hand and lips or face; the whole upper-body frame without hand or mouth segmentation. Population: automatic cued speech recognition systems (hand cues, lips or both, from video to phonemes, syllables or words) first public before 2025-02; cue synthesis, perception and neuroimaging studies, temporal segmentation without recognition and system definitions are excluded; versions count once; first public within six months of 2025-08 is concurrent.
- Used in: [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../../reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition |  |  |
| Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition | 2021 |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| Multistream neural architectures for cued-speech recognition using a pre-trained visual feature extractor and constrained CTC decoding |  |  |
| Cross-Modal Mutual Learning for Cued Speech Recognition | 2022 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus |  |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding |  |  |
| Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| Automatic Recognition of Gesture Identity and Onset of Cued-Speech | 2023 |  |
| AUTOMATIC RECOGNITION OF GESTURE IDENTITY AND ONSET OF CUED-SPEECH | 2024 |  |
| isca-aboutabit06_interspeech |  |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus | 2023 |  |
| Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects | 2009 |  |
| isca-heracleous09_interspeech |  |  |
| Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach | 2018 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and transformers | 2023 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding | 2023 |  |

## decoder-internal-interpretability

- Table: [`decoder-internal-interpretability.csv`](decoder-internal-interpretability.csv) (7345 slot-filled, 38 pattern match, usual design in 32, 1 read in full)
- Inclusion rule: Studies that analyse what a trained decoder of speech from a non-acoustic or acoustic signal (neural, EMG, articulatory, video, audio) relies on, by input attribution (saliency, gradients, occlusion, channel importance), probing of hidden layers, or interventions on internal activations (activation patching, unit ablation, causal scrubbing). Boundary: architecture ablations that retrain model variants and brain-mapping studies without a trained decoder are excluded; versions of one study count once; ledger pattern matches are an upper bound.
- Used in: [Mechanistic Interpretability of Brain-to-Speech Models Across Speech Modes](../../reviews/mechanistic-interpretability-of-brain-to-speech-models-across-speech-modes/), [Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network](../../reviews/speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro/)

## deep-bottleneck-visual-features-lipreading

- Table: [`deep-bottleneck-visual-features-lipreading.csv`](deep-bottleneck-visual-features-lipreading.csv) (7345 slot-filled, 975 pattern match, usual design in 96, 7 read in full)
- Inclusion rule: Lip-reading, VSR or AVSR decoders of the one filtered population (ledger names optical-camera input and lip reading, VSR or AVSR; non-decoders removed), classified by the visual front end their full text names: bottleneck features, deep autoencoder, learned deep features (CNN, DBN, autoencoder, DNN), a neural network on pixel input, hand-crafted features (DCT, PCA, AAM, HOG, LBP), and hand-crafted features injected into a hidden or bottleneck layer during training or trained to be complementary to them. Boundary: a study counts under every design its text names, related-work mentions included (upper bound); versions count once; dated against 2016-03; bottleneck features computed from PCA, LBP or scattering inputs are not pixel input; priors found by citation tracking outside this population (Sui et al. ICASSP 2015, target ref. [8]; Takashima et al. 2015) are named and read separately.
- Used in: [Deep Complementary Bottleneck Features for Visual Speech Recognition](../../reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition/), [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../../reviews/integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/), [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../../reviews/listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/)

## diffusion-latent-targets-in-neural-speech-synthesis

- Table: [`diffusion-latent-targets-in-neural-speech-synthesis.csv`](diffusion-latent-targets-in-neural-speech-synthesis.csv) (7345 slot-filled, 218 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Speech-audio synthesis or reconstruction from neural recordings (scalp EEG, MEG, fMRI, ECoG, sEEG, intracortical), any task (produced, attempted, imagined or heard speech), keyword population of 218 unique studies whose main text was checked for diffusion-model terms. Design compared: whether a diffusion model generates the audio, and whether neural activity is mapped into an intermediate latent of a frozen diffusion model at a chosen reverse step. Boundary: diffusion named only in references, reviews or as future work does not count; versions merged by title; usual approach counted on the intracortical synthesis decoders first public before 2026-01 (target first public 2026-07, bioRxiv v1).
- Used in: [Diffusion Latent Representations for Neural Decoding](../../reviews/diffusion-latent-representations-for-neural-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| doi-10.1038-s41586-025-09127-3 |  |  |
| Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus | 2021 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Brain2voice 2.0: High-performance voice synthesis brain-computer interface | 2026 |  |
| Diffusion Latent Representations for Neural Decoding | 2026 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| An instantaneous voice-synthesis neuroprosthesis | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2025 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |

## diffusion-model-eeg-decoding

- Table: [`diffusion-model-eeg-decoding.csv`](diffusion-model-eeg-decoding.csv) (7345 slot-filled, 13 pattern match, usual design in 3, 3 read in full)
- Inclusion rule: EEG decoding studies (classification, text or speech decoding) that train a denoising diffusion model as part of the decoder, either jointly with a classifier, as a feature learner, or to generate training samples. Boundary: diffusion used only to synthesize EEG with no decoding result, reviews, and 'diffusion' in a non-generative sense (drift-diffusion, diffusion MRI) are excluded; versions of one study count once.
- Used in: [Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG](../../reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg/), [Lightweight Diffusion-based Framework for Online Imagined Speech Decoding in Aphasia](../../reviews/lightweight-diffusion-based-framework-for-online-imagined-speech-decoding-in-aphasia/), [MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding](../../reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding/)

## du-in-seeg-word-classifier-architecture

- Table: [`du-in-seeg-word-classifier-architecture.csv`](du-in-seeg-word-classifier-architecture.csv) (7345 slot-filled, 6 pattern match, usual design in 3, 3 read in full)
- Inclusion rule: Decoders evaluated on the Du-IN sEEG 61-word reading task with per-subject models; design compared: decoder architecture and whether it is pretrained on unlabelled recordings of the same subject. Boundary: models re-run as baselines inside another paper are not separate studies; reviews and papers that only cite the dataset are excluded; versions merged by title.
- Used in: [BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics](../../reviews/brainstratify-coarse-to-fine-disentanglement-of-intracranial-neural-dynamics/), [NeuroSketch: A Practical Design Recipe for Neural Decoding](../../reviews/neurosketch-a-practical-design-recipe-for-neural-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals | 2024 |  |
| BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics | 2025 |  |
| A Robust Multi-Scale Framework with Test-Time Adaptation for sEEG-Based Speech Decoding | 2025 |  |
| NeuroSketch: A Practical Design Recipe for Neural Decoding | 2025 |  |
| Du-IN-v2: Unleashing the Power of Vector Quantization for Decoding Cognitive States from Intracranial Neural Signals | 2024 |  |

## ecog-speech-activity-detector-design

- Table: [`ecog-speech-activity-detector-design.csv`](ecog-speech-activity-detector-design.csv) (7345 slot-filled, 22 pattern match, usual design in 1, 0 read in full)
- Inclusion rule: Detectors that decide speech present versus absent over time (frame- or segment-level speech/non-speech states, speech onsets or offsets) from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical; fNIRS checked), in any speech mode; the candidate set and include/exclude decisions of the topic table components/M06/neural-speech-event-detection.json, re-dated to this target (first public 2014-01). Design compared: recorded signal and detector front end (spike rates, fixed band power, or data-selected electrode-by-frequency features). Boundary: speech-versus-rest readouts not scored against speech timing (for example online articulation-versus-rest cursor control scored by target hits, and trial-level imagined-vowel-versus-no-action classification, both in the target's reference list) is recorded as a boundary prior and excluded from the count; acoustic voice activity detection, reviews and analyses without a detector are excluded; versions merged by title. Precedents from any neural signal count; surface EMG and other non-neural sensors are outside this population because their detectors work on articulator muscle activity rather than cortical activity.
- Used in: [Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals](../../reviews/joint-spatial-spectral-feature-space-clustering-for-speech-activity-detection-from-ecog-signals/)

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

## eeg-acoustic-feature-regression-backbone

- Table: [`eeg-acoustic-feature-regression-backbone.csv`](eeg-acoustic-feature-regression-backbone.csv) (7345 slot-filled, 116 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: Neural-network decoders that regress a continuous acoustic feature of heard speech (speech envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded while people listen to speech. Boundary: linear backward decoders, TRF and CCA, match/mismatch and attention classification networks without a regressed output, intracranial, MEG-only and fMRI recordings, imagery, covert and production tasks, text or semantic output, datasets, reviews and neurophysiology studies are excluded; versions and further reports of one study are merged by title; works the target cites and works described by the included studies are screened by the same rule, also when the collection has no source text for them. One population for M06 and M12.
- Used in: [DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction](../../reviews/dmf2mel-a-dynamic-multiscale-fusion-network-for-eeg-driven-mel-spectrogram-reconstruction/), [SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding](../../reviews/sense-semantic-neural-speech-synthesis-from-brain-dynamics-via-spatial-graph-encoding/), [SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG](../../reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg/), [State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG](../../reviews/state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg/)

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
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding |  |  |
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
| Robust decoding of the speech envelope from EEG recordings through deep neural networks | 2022 |  |
| Decoding auditory EEG responses using an adapted WaveNet | 2023 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG | 2024 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods. |  |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2022 |  |
| Contrastive representation learning with transformers for robust auditory EEG decoding | 2025 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |

## eeg-emg-fusion-architecture

- Table: [`eeg-emg-fusion-architecture.csv`](eeg-emg-fusion-architecture.csv) (7345 slot-filled, 30 pattern match, usual design in 8, 2 read in full)
- Inclusion rule: Speech, tone or articulation decoders that record scalp EEG together with surface EMG and combine the two inside one model; the design value is the fusion form named in the full text (cross-modal or bidirectional attention, feature concatenation, late or decision-level fusion), and studies that record EMG only as an EEG artifact are counted separately. Boundary: non-speech EEG-EMG fusion (limb movement), reviews and datasets without decoding are excluded from the usual-approach reading but stay in the pattern-match population; versions of one study count once.
- Used in: [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../../reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/)

## eeg-imagined-speech-region-partitioned-experts

- Table: [`eeg-imagined-speech-region-partitioned-experts.csv`](eeg-imagined-speech-region-partitioned-experts.csv) (7345 slot-filled, 179 pattern match, usual design in 61, 3 read in full)
- Inclusion rule: Population: scalp-EEG decoders of imagined, inner, covert or silent speech (any output: class labels, text or audio; EEG alone or fused with EMG or fMRI), merged by title into studies. Design compared: whether channels are partitioned by scalp or cortical region and each region is encoded by its own encoder (expert) before fusion, against one encoder over all channels. Boundary: channel selection, attention weights or graph edges inside one encoder do not count; separate encoders per signal type (EEG and EMG) or per feature view do not count; reviews, data descriptors without a decoder, neural analyses without a decoder, speaker identification and intracranial recordings are excluded; versions count once. prior = first public before 2025-07-29; [concurrent] 2025-07-29 to 2026-07-29; [later] after 2026-07-29 (target first public 2026-01-29, arXiv v1).
- Used in: [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../../reviews/a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/), [BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding](../../reviews/brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The Performance of a Lip-Sync Imagery Model... (Naebi & Feng) | 2023 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI | 2024 |  |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding |  |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| Toward asynchronous EEG-based BCI: Detecting imagined words segments in continuous EEG signals |  |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder |  |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals | 2022 |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| Inner speech recognition through electroencephalographic signals |  |  |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech |  |  |
| NeuroTalk: Towards Voice Reconstruction from EEG during Imagined Speech | 2023 |  |
| Towards Voice Reconstruction from EEG during Imagined Speech |  |  |
| Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models |  |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG | 2023 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG |  |  |
| Neural Speech Embeddings for Speech Synthesis Based on Deep Generative Networks |  |  |
| Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals | 2024 |  |
| Towards unified neural decoding of perceived, spoken and imagined speech from EEG signals | 2024 |  |
| Neuro-structure based electroencephalography decoding and understanding of speech and emotion | 2024 |  |
| Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals | 2024 |  |
| Imagined Speech and Visual Imagery as Intuitive Paradigms for Brain-Computer Interfaces | 2024 |  |
| Towards Personalized Brain-Computer Interface Application Based on Endogenous EEG Paradigms | 2024 |  |
| EEG-based Mental Imagery Task Adaptation via Ensemble of Weight-Decomposed Low-Rank Adapters | 2024 |  |
| Towards Dynamic Neural Communication and Speech Neuroprosthesis Based on Viseme Decoding |  |  |
| Transfer learning for covert speech classification using EEG Hilbert envelope and temporal fine structure | 2025 |  |
| Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure |  |  |
| Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer |  |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| Decoding non-invasive brain activity with novel deep-learning approaches |  |  |
| Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication | 2025 |  |
| Toward practical BCI: a real-time wireless imagined speech EEG decoding system | 2025 |  |
| Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System | 2025 |  |
| Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System |  |  |
| CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding | 2025 |  |
| CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding | 2025 |  |
| MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding |  |  |
| MultiDiffNet: A Unified Diffusion Framework for Generalizable Brain Decoding | 2025 |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG | 2025 |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG | 2025 |  |
| NeuroSketch: A Practical Design Recipe for Neural Decoding | 2025 |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG |  |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG | 2025 |  |
| BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding | 2026 |  |
| EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Does EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture | 2026 |  |
| Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding |  |  |
| Decoding silent reading from non-invasive EEG | 2026 |  |
| A Transparent Baseline for Subject-Independent Imagined Speech EEG Decoding | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG |  |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques |  |  |
| ArEEG: an Open-Access Arabic Inner Speech EEG Dataset | 2025 |  |
| An EEG-based Imagined Speech Database for comparing Paradigm Designs | 2025 |  |
| A Dataset with Bilingual TV Commands for Silent Speech Interfaces Using Electroencephalographic Signals | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| Exploring inter-trial coherence for inner speech classification in EEG-based brain-computer interface |  |  |
| Large-scale training data enhances silent speech decoding with around-ear EEG |  |  |
| Classification of Visual Imagery and Imagined Speech EEG based Brain Computer Interfaces using 1D Convolutional Neural Network | 2024 |  |
| Imagined Speech Reconstruction with 3D Neural Metabolism and Large Language Model Integration | 2025 |  |
| Towards decoding inner speech from EEG and MEG | 2025 |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| EEG-based Neural Representation and Decoding of Imagined Phonemes | 2025 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2025 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Towards Voice Reconstruction from EEG during Imagined Speech | 2023 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| Inner Speech Classification Using Deep Learning Techniques for EEG-Based Brain-Computer Interfaces | 2026 |  |
| Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework | 2026 |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| Electroencephalogram (EEG) Based Imagined Speech Decoding and Recognition | 2019 |  |
| Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach | 2026 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Synthesizing intelligible utterances from EEG of imagined speech |  |  |
| How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs | 2025 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI |  |  |
| Imagined Speech Classification Using EEG and Deep Learning |  |  |
| Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables | 2024 |  |
| Feature Generation with Genetic Algorithms for Imagined Speech EEG Signal Classification | 2025 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features |  |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making It Reproducible | 2022 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods |  |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition | 2025 |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| A hybrid neural network based on the small-world network for inner speech recognition | 2024 |  |
| A Lightweight Real-Time EEG-Based Brain-Computer Interface for Imagined Speech-Controlled Robotics via Machine Learning | 2026 |  |
| Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery | 2026 |  |
| Deep learning for inner speech recognition: EEGNet vs spectro-temporal Transformer on bimodal EEG-fMRI | 2025 |  |
| Preliminary study for intonation classification of imagined speech for brain-computer interface applications | 2022 |  |
| Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations | 2025 |  |
| EEG-based imagined speech analysis using functional connectivity | 2026 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| Functional Connectivity and Hilbert-Based Features for Covert Speech EEG Variability Analysis | 2025 |  |
| Functional Connectivity and Hilbert-Based Features for Covert Speech EEG Variability Analysis and Classification |  |  |
| Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding | 2026 |  |
| EEG-based Voice Conversion: Hearing the Voice of Your Brain |  |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG | 2023 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG |  |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography | 2023 |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography |  |  |
| Towards Sentence Level Imagined Speech Generation from EEG signals | 2025 |  |
| Towards Sentence Level Imagined Speech Generation from EEG signals |  |  |
| Inner Speech Recognition Using EEG Signals with Reservoir Computing | 2025 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Inner Speech Recognition Using EEG Signals with Reservoir Computing |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model (v3; 2 approved with reservations) | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Linguistic representation of vowels in speech imagery EEG | 2022 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted | 2023 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Chisco: An EEG-based BCI dataset for decoding of imagined speech | 2024 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning | 2024 |  |
| Decoding imagined speech from EEG data: a hybrid deep learning approach to capturing spatial and temporal features | 2024 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features | 2024 |  |
| Stochasticity as a solution for overfitting: non-invasive EEG imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Study on speech imagery electroencephalography decoding of Chinese words (CAM-Net) | 2025 |  |
| How low can you go: evaluating electrode reduction methods for EEG | 2025 |  |
| How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs | 2025 |  |
| ArEEG: an Open-Access Arabic Inner Speech EEG Dataset | 2025 |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| An EEG-based Imagined Speech Database for comparing Paradigm Designs | 2025 |  |
| An EEG-based Imagined Speech Database for comparing Paradigm Designs | 2025 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| An open dataset of multidimensional signals based on different speech patterns in pragmatic Mandarin | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech | 2025 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2025 |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2017 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Study on speech imagery electroencephalography decoding of Chinese words based on the CAM-Net model | 2025 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |
| Decoding imagined speech: role of electrode localization and subject-specific classification | 2026 |  |
| A Dataset with Bilingual TV Commands for Silent Speech Interfaces Using Electroencephalographic Signals | 2026 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |
| Comparison of Lightweight EEG Pipelines for Silent Speech Interfaces | 2026 |  |
| EEG-based Neural Representation and Decoding of Imagined Phonemes |  |  |
| Does spoken speech teach imagined speech? Leakage-controlled linear baselines on three public datasets (sEMG + EEG) |  |  |
| Graph-Riemannian Multi-View Fusion for Subject-Specific EEG Imagined Speech Decoding: A Held-Out Evaluation on the BCIC2020-IV Official Test Set |  |  |
| Does spoken speech teach imagined speech? Leakage-controlled linear baselines on three public datasets (sEMG + EEG) | 2026 |  |
| MDRG: Graph-Riemannian Multi-View Fusion for EEG Imagined Speech Decoding (companion: Int. J. Intelligent Engineering and Systems 2026) | 2026 |  |

## eeg-speech-envelope-decoder-architecture

- Table: [`eeg-speech-envelope-decoder-architecture.csv`](eeg-speech-envelope-decoder-architecture.csv) (7345 slot-filled, 165 pattern match, usual design in 27, 6 read in full)
- Inclusion rule: Decoders that reconstruct the speech envelope (or relate continuous speech features to EEG) from scalp or ear EEG recorded while participants listen to speech: linear backward (stimulus-reconstruction) decoders and CCA, nonlinear neural-network reconstruction, and neural-network match/mismatch models; attention decoding counts when it works through envelope reconstruction. Boundary: neural networks that classify attention from EEG alone, without a speech input, are excluded; MEG is excluded; also excluded are forward-only (encoding/TRF) neurophysiology without a backward decoder, phase or coherence analyses, reviews, editorials, toolboxes, intracranial or stereotactic recordings, production tasks and isolated-phoneme classification. Versions and further reports of one study are merged. prior = first public before 2022-03; [concurrent] 2022-03 to 2023-03 (target first public 2022-09, bioRxiv 10.1101/2022.09.28.509945); [later] after 2023-03.
- Used in: [Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment](../../reviews/brain-inspired-cascaded-eeg-speech-decoding-with-conformal-calibration-and-adaptive-exit-simulation/), [Decoding of the speech envelope from EEG using the VLAAI deep neural network](../../reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network/), [Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG](../../reviews/subject-disentanglement-neural-network-for-speech-envelope-reconstruction-from-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods | 2019 |  |
| Neurophysiological Indices of Audiovisual Speech Processing Reveal a Hierarchy of Multisensory Integration Effects | 2021 |  |
| Eye Can Hear Clearly Now: Inverse Effectiveness in Natural Audiovisual Speech Processing Relies on Long-Term Crossmodal Temporal Integration | 2016 |  |
| Decoding Speech Comprehension from Continuous EEG recordings | 2019 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2022 |  |
| Robust EEG-Based Decoding of Auditory Attention With High-RMS-Level Speech Segments in Noisy Conditions | 2020 |  |
| A Comparison of Regularization Methods in Forward and Backward Models for Auditory Attention Decoding | 2018 |  |
| Decoding the Attended Speaker From EEG Using Adaptive Evaluation Intervals Captures Fluctuations in Attentional Listening | 2020 |  |
| A Speech-Level–Based Segmented Model to Decode the Dynamic Auditory Attention States in the Competing Speaker Scenes | 2021 |  |
| Ear-EEG Measures of Auditory Attention to Continuous Speech | 2022 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Relating the Fundamental Frequency of Speech with EEG Using a Dilated Convolutional Network |  |  |
| EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning | 2020 |  |
| Neural Entrainment to Natural Speech Envelope Based on Subject Aligned EEG Signals |  |  |
| Towards a Greater Understanding of the Neurophysiology of Natural Audiovisual Speech Processing: a System Identification Approach to EEG | 2016 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope | 2018 |  |
| Effect of number and placement of EEG electrodes on measurement of neural tracking | 2020 |  |
| pmc-6756133-taskatt |  |  |
| pmc-8480853-envelopespeechmusic |  |  |
| avsp-tan19b-corttrack4yo |  |  |
| pmc-12956257-avcocktail |  |  |
| pmc-5938416-bayesatt |  |  |
| pmc-6636082-thetadelta |  |  |
| pmc-6657402-selatt |  |  |
| pmc-7083526-snhl |  |  |
| pmc-7147120-hearingent |  |  |
| pmc-7200998-highgamma |  |  |
| pmc-7828508-onlineaad |  |  |
| pmc-8032942-hanoisereduction |  |  |
| pmc-8304083-spatialatt |  |  |
| pmc-9305413-alpha |  |  |
| pmc-8333999-cmaatt |  |  |
| pmc-8365753-dualspk |  |  |
| pmc-9039340-sungtrack |  |  |
| pmc-9396306-cientrain |  |  |
| pmc-9874229-bimodal |  |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods | 2019 |  |
| Neurophysiological Indices of Audiovisual Speech Processing Reveal a Hierarchy of Multisensory Integration Effects | 2021 |  |
| Eye Can Hear Clearly Now: Inverse Effectiveness in Natural Audiovisual Speech Processing Relies on Long-Term Crossmodal Temporal Integration | 2016 |  |
| Decoding Speech Comprehension from Continuous EEG recordings | 2019 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2022 |  |
| Robust EEG-Based Decoding of Auditory Attention With High-RMS-Level Speech Segments in Noisy Conditions | 2020 |  |
| A Comparison of Regularization Methods in Forward and Backward Models for Auditory Attention Decoding | 2018 |  |
| Decoding the Attended Speaker From EEG Using Adaptive Evaluation Intervals Captures Fluctuations in Attentional Listening | 2020 |  |
| A Speech-Level–Based Segmented Model to Decode the Dynamic Auditory Attention States in the Competing Speaker Scenes | 2021 |  |
| Ear-EEG Measures of Auditory Attention to Continuous Speech | 2022 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Relating the Fundamental Frequency of Speech with EEG Using a Dilated Convolutional Network |  |  |
| EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning | 2020 |  |
| Neural Entrainment to Natural Speech Envelope Based on Subject Aligned EEG Signals |  |  |
| Towards a Greater Understanding of the Neurophysiology of Natural Audiovisual Speech Processing: a System Identification Approach to EEG | 2016 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope | 2018 |  |
| Effect of number and placement of EEG electrodes on measurement of neural tracking | 2020 |  |
| pmc-6756133-taskatt |  |  |
| pmc-8480853-envelopespeechmusic |  |  |
| avsp-tan19b-corttrack4yo |  |  |
| pmc-12956257-avcocktail |  |  |
| pmc-5938416-bayesatt |  |  |
| pmc-6636082-thetadelta |  |  |
| pmc-6657402-selatt |  |  |
| pmc-7083526-snhl |  |  |
| pmc-7147120-hearingent |  |  |
| pmc-7200998-highgamma |  |  |
| pmc-7828508-onlineaad |  |  |
| pmc-8032942-hanoisereduction |  |  |
| pmc-8304083-spatialatt |  |  |
| pmc-9305413-alpha |  |  |
| pmc-8333999-cmaatt |  |  |
| pmc-8365753-dualspk |  |  |
| pmc-9039340-sungtrack |  |  |
| pmc-9396306-cientrain |  |  |
| pmc-9874229-bimodal |  |  |

## eeg-speech-regression-network-output-feedback

- Table: [`eeg-speech-regression-network-output-feedback.csv`](eeg-speech-regression-network-output-feedback.csv) (7345 slot-filled, 31 pattern match, usual design in 10, 3 read in full)
- Inclusion rule: Neural networks that regress a continuous speech representation (envelope, mel spectrogram or waveform) from scalp EEG recorded while participants listen to speech. Boundary: linear backward decoders, match/mismatch and attention classifiers without a speech regression output, encoding models, imagined or produced speech, MEG, fMRI and intracranial recordings, reviews and neurophysiology studies are excluded; versions and further reports of one study are merged. prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08; [later] after 2026-08 (target first public 2026-02, arXiv 2602.19395).
- Used in: [DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG](../../reviews/decaf-dynamic-envelope-context-aware-fusion-for-speech-envelope-reconstruction-from-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG | 2025 |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding | 2026 |  |
| NEUROTOKEN: Joint Source and Directional AAD with Envelope Decoding via Conditional Flow Matching | 2026 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2023 |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods | 2019 |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2023 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2022 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG | 2024 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2022 |  |
| Contrastive representation learning with transformers for robust auditory EEG decoding | 2025 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |
| EEG-Based Short-Time Auditory Attention Detection Using Multi-Task Deep Learning | 2020 |  |

## eeg-text-decoder-language-model-conditioning

- Table: [`eeg-text-decoder-language-model-conditioning.csv`](eeg-text-decoder-language-model-conditioning.csv) (7345 slot-filled, 688 pattern match, usual design in 11, 3 read in full)
- Inclusion rule: Population: decoders of scalp EEG or MEG whose output is open-vocabulary multi-word text (token, word or character sequences generated or decoded for sentences that are read, heard, typed or imagined). Excluded: invasive and fMRI-only studies, isolated-unit or closed-set classifiers, sentence or word retrieval without generated text, acoustic output, neurophysiology, datasets, reviews. Studies the target cites are included even without source text in the collection. Versions merged by title. Design compared: how the decoded brain information reaches the language model (A continuous representation into a pretrained LM; B decoded units then LM search, rescoring or rewriting; C decoded labels as a text prompt beside the embeddings; D decoder trained from scratch). Boundary: a domain prompt naming the recording task, dataset or subject is recording information, not a decoded label. Window: prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08 (target first public 2026-02, arXiv v1); [later] after 2026-08.
- Used in: [Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding](../../reviews/bridging-brain-signals-and-language-a-deep-learning-approach-to-eeg-to-text-decoding/), [Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding](../../reviews/escaping-the-bleu-trap-a-signal-grounded-framework-with-decoupled-semantic-guidance-for-eeg-to-text-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| EEG-to-words/sentences decoding: AugVAE-EEG pipeline with EMG-adapted transformer | 2025 |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Brain-to-Text Decoding: A Non-invasive Approach via Typing |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication | 2025 |  |
| DELTA: Language Diffusion-based EEG-to-Text Architecture | 2025 |  |
| Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding | 2026 |  |
| MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training |  |  |
| Hierarchic-EEG2Text: Assessing EEG-To-Text Decoding across Hierarchical Abstraction Levels | 2026 |  |
| Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding | 2026 |  |
| SENSE: Efficient EEG-to-Text via Privacy-Preserving Semantic Retrieval | 2026 |  |
| SENSE: Efficient EEG-to-Text via Privacy-Preserving Semantic Retrieval | 2026 |  |
| Brain-CLIPLM: Semantic Compression for EEG-to-Text Decoding | 2026 |  |
| Brain-CLIPLM: Semantic Compression for EEG-to-Text Decoding | 2026 |  |
| RAG-based EEG-to-Text Translation Using Deep Learning and LLMs | 2026 |  |
| RAG-Based EEG-to-Text Translation Using Deep Learning and LLMs | 2026 |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings |  |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings | 2026 |  |
| Is EEG-to-Text Feasible in Real-World Scenarios? An In-Depth Analysis Using a Neuropsychology-Inspired Benchmark | 2026 |  |
| COFETT: Re-examining EEG-to-Text Feasibility with a Teacher-Forcing-Free Benchmark | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings | 2026 |  |
| Decoding silent reading from non-invasive EEG | 2026 |  |
| Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings |  |  |
| Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings | 2026 |  |
| Decoding silent reading from non-invasive EEG |  |  |
| Decoding silent reading from non-invasive EEG | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding |  |  |
| Integrating Language Models into Listened and Imagined Speech Decoding from MEG | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text |  |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| Noninvasive decoding of typed sentences from human brain activity | 2026 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG | 2026 |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| Brain-CLIPLM: semantic compression for EEG-to-text decoding | 2026 |  |
| Towards Sentence Level Imagined Speech Generation from EEG signals |  |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Brain-CLIPLM: semantic compression for EEG-to-text decoding | 2026 |  |
| Brain-CLIPLM: semantic compression for EEG-to-text decoding | 2026 |  |
| Noninvasive decoding of typed sentences from human brain activity | 2026 |  |

## eeg-text-generator-source-space-representation

- Table: [`eeg-text-generator-source-space-representation.csv`](eeg-text-generator-source-space-representation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Scalp-EEG or MEG decoders whose output is open-vocabulary multi-word text (sentence, word, character or phoneme sequence), from language that is read, heard, typed, spoken or imagined; versions merged by title. Excluded: other recording modalities (invasive, fMRI, fNIRS, non-brain), isolated-unit, closed-set or retrieval output, acoustic output only, datasets without a decoder of their own, reviews. Design compared: the representation the text decoder reads, either sensor-space signals (channels or features derived from them without a head model) or an anatomical source-space representation (inverse solution on a cortical head model). prior = first public before 2026-02; [concurrent] 2026-02 to 2027-02 (target first public 2026-08, Research Square v1); [later] after 2027-02.
- Used in: [Reconstructing the brain's language network from non-invasive EEG enables interpretable speech decoding](../../reviews/reconstructing-the-brain-s-language-network-from-non-invasive-eeg-enables-interpretable-speech-decoding/)

## elm-classifier-imagined-speech-eeg

- Table: [`elm-classifier-imagined-speech-eeg.csv`](elm-classifier-imagined-speech-eeg.csv) (7345 slot-filled, 167 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: Studies that classify imagined, covert, unspoken or inner speech from scalp EEG into a closed set (ledger pattern; the target-time population adds a full-text pattern over the whole wiki, classified). Design compared: the decoder stack, i.e. the classifier family (ELM and kernel variants against SVM, LDA, sparse logistic regression and others), sub-trial segmentation with a majority vote over segment outputs, and sparse (Lasso or L1) feature selection. Boundary: ECoG, fMRI, perception-only, ERP-only and review papers are excluded; versions count once; works first public from 2016-06 on are [concurrent] or [later], not prior; cited priors absent from the wiki are named, not counted.
- Used in: [A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech](../../reviews/a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech/), [Multiclass covert speech classification using extreme learning machine](../../reviews/multiclass-covert-speech-classification-using-extreme-learning-machine/), [Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram](../../reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2017 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Brain wave recognition of words | 1997 |  |
| doi-10.5220-0003769603700373 | 2012 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |

## emg-command-classifier-family

- Table: [`emg-command-classifier-family.csv`](emg-command-classifier-family.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Surface-EMG closed-set classifiers of isolated words, phrases, syllables, letters or commands, first public before 2025-11; the design compared is the classifier family: hand-crafted feature vectors with a classical or shallow classifier (HMM, SVM, LDA, DTW, naive Bayes, LVQ, random forest, small feed-forward network) versus a learned deep network on raw or spectral input. Boundary: same population as the M05 topic; a study comparing both counts as both compared.
- Used in: [EMG Based Silent Speech Recognition](../../reviews/emg-based-silent-speech-recognition/), [Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities](../../reviews/silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities/)

## emg-feature-temporal-context

- Table: [`emg-feature-temporal-context.csv`](emg-feature-temporal-context.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Surface-EMG speech decoders classified by per-window input features and whether they add temporal context across windows (deltas or context differences of time-domain values). Boundary: EMG used only beside audio, gesture or non-speech EMG, and reviews excluded; versions count once; usual-approach counts use the surface-EMG decoders first public before 2006-03.
- Used in: [Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography](../../reviews/sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography/)

## emg-feature-window-parameters

- Table: [`emg-feature-window-parameters.csv`](emg-feature-window-parameters.csv) (7345 slot-filled, 126 pattern match, usual design in 16, 7 read in full)
- Inclusion rule: Surface-EMG speech decoders (recognition or synthesis) whose full text states the analysis frame window and shift, classified by how the setting is chosen: one fixed setting for all speakers (short, 20-32 ms; long, 40 ms or more), a comparison of several settings, or a per-speaker setting chosen on held-out data. Boundary: EMG studies with no speech decoder, ultrasound or video systems whose window applies to the audio target, theses and reviews reporting other studies, and audio-side frame settings are excluded; versions count once.
- Used in: [Towards a Practical Silent Speech Recognition System](../../reviews/towards-a-practical-silent-speech-recognition-system/)

## emg-isolated-unit-recognizer-features-and-classifier

- Table: [`emg-isolated-unit-recognizer-features-and-classifier.csv`](emg-isolated-unit-recognizer-features-and-classifier.csv) (7345 slot-filled, 238 pattern match, usual design in 3, 4 read in full)
- Inclusion rule: Surface-EMG recognizers of isolated speech units (vowels, phones, words); design compared is the input unit (a segmented utterance record versus single short frames) and the classifier family; the dated population is first public before 2003-03, resolved from the papers themselves or from the descriptions in the target and in Betts and Jorgensen 2005. Boundary: EMG studies with no recognizer, reviews, EEG-only or acoustic-microphone systems excluded; versions once; the CHI 2003 extended abstract of the same vowel experiment is merged with the target.
- Used in: [Speech Recognition Using EMG; Mime Speech Recognition](../../reviews/speech-recognition-using-emg-mime-speech-recognition/)

## emg-session-independent-recognizer-frontend

- Table: [`emg-session-independent-recognizer-frontend.csv`](emg-session-independent-recognizer-frontend.csv) (7345 slot-filled, 34 pattern match, usual design in 3, 2 read in full)
- Inclusion rule: Surface-EMG speech decoders tested on a recording session not used for training (electrodes re-attached), classified by the frame or token classifier that feeds the decoder: generative Gaussian-mixture HMM, discriminative non-neural (SVM), or neural network. Boundary: same-session splits, pooled random splits without a named held-out session, EMG-to-speech without recognition, non-EMG sensors and reviews excluded; versions merged; prior = first public before 2018-03.
- Used in: [Domain-Adversarial Training for Session Independent EMG-based Speech Recognition](../../reviews/domain-adversarial-training-for-session-independent-emg-based-speech-recognition/)

## emg-speech-encoder-input-and-sequence-model

- Table: [`emg-speech-encoder-input-and-sequence-model.csv`](emg-speech-encoder-input-and-sequence-model.csv) (7345 slot-filled, 83 pattern match, usual design in 18, 3 read in full)
- Inclusion rule: Surface-EMG speech decoders (synthesis or recognition) classified by input representation (hand-crafted time-domain features vs learned convolution over minimally filtered EMG) and sequence model (feed-forward, recurrent, Transformer or Conformer). Boundary: EMG used only as an auxiliary channel to audio, gesture or non-speech EMG, and reviews are excluded; versions counted once.
- Used in: [An Improved Model for Voicing Silent Speech](../../reviews/an-improved-model-for-voicing-silent-speech/), [EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals](../../reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals/), [Non-invasive electromyographic speech neuroprosthesis: a geometric perspective](../../reviews/non-invasive-electromyographic-speech-neuroprosthesis-a-geometric-perspective/), [Synthesizing Speech from Electromyography using Voice Transformation Techniques](../../reviews/synthesizing-speech-from-electromyography-using-voice-transformation-techniques/), [Towards Continuous Speech Recognition Using Surface Electromyography](../../reviews/towards-continuous-speech-recognition-using-surface-electromyography/)

## emg-to-speech-intermediate-target

- Table: [`emg-to-speech-intermediate-target.csv`](emg-to-speech-intermediate-target.csv) (7345 slot-filled, 54 pattern match, usual design in 37, 4 read in full)
- Inclusion rule: Surface-EMG speech synthesis or voicing studies (EMG to audible speech), classified by the intermediate target the EMG model predicts before the waveform: spectral acoustic features (mel, MFCC, vocoder parameters), self-supervised speech units, articulatory features (EMA-type trajectories), or text/phonemes. Boundary: EMG recognition to text only, EMG as an auxiliary channel to audio, non-speech EMG and reviews are excluded when read; a study can use several targets; versions count once.
- Used in: [Articulatory Feature Prediction from Surface EMG during Speech Production](../../reviews/articulatory-feature-prediction-from-surface-emg-during-speech-production/), [Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion](../../reviews/diff-ets-learning-a-diffusion-probabilistic-model-for-electromyography-to-speech-conversion/), [DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets](../../reviews/diffmv-ets-diffusion-based-multi-voice-electromyography-to-speech-conversion-using-speaker-independe/), [emg2speech: Synthesizing speech from electromyography using self-supervised speech models](../../reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models/)

## emg-to-speech-timing-alignment

- Table: [`emg-to-speech-timing-alignment.csv`](emg-to-speech-timing-alignment.csv) (7345 slot-filled, 76 pattern match, usual design in 28, 4 read in full)
- Inclusion rule: Surface-EMG-to-speech synthesis studies (audio or acoustic-feature output), classified by how the EMG time axis is mapped to the audio target: frame-synchronous regression on DTW-aligned targets, explicit duration prediction with a length regulator, or attention-based sequence-to-sequence. Boundary: EMG-to-text recognition, EMG used only as an auxiliary channel to audio, and reviews are excluded; versions counted once; pattern-match counts are upper bounds.
- Used in: [Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language](../../reviews/sequence-to-sequence-voice-reconstruction-for-silent-speech-in-a-tonal-language/)

## emg-word-recognition-beyond-training-vocabulary

- Table: [`emg-word-recognition-beyond-training-vocabulary.csv`](emg-word-recognition-beyond-training-vocabulary.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Recognizers of words or phones from non-acoustic speech-production signals measured on the speaker (surface EMG, articulography, ultrasound, neural recordings), classified by the recognition unit (whole-word models, isolated phoneme classes, or words composed from sub-word models) and by whether any test word is absent from training. Boundary: acoustic-microphone and lip-video-only recognizers, reviews and non-decoders excluded; versions of one study count once; usual-approach counts use the surface-EMG decoders first public before 2006-03.
- Used in: [Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography](../../reviews/sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography/)

## event-lip-temporal-aggregation

- Table: [`event-lip-temporal-aggregation.csv`](event-lip-temporal-aggregation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders that recognise speech (words, sentences or sounds) from lip event streams recorded by an event camera, visual-only or audio-visual. The design compared is where temporal modelling sits relative to spatial pooling. Boundary: event cameras used for faces without speech recognition (action units, facial analysis, speaker identity), speech enhancement, frame-video lip readers that only cite event work, and reviews are excluded; versions of one study count once.
- Used in: [TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading](../../reviews/tvta-trajectory-aware-viseme-guided-temporal-aggregation-for-event-based-lip-reading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading | 2026 |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading | 2026 |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading | 2026 |  |
| Neuromorphic Lip-reading with signed spiking gated recurrent units | 2024 |  |
| Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading | 2022 |  |
| Multi-Grained Spatio-Temporal Features Perceived Network for Event-Based Lip-Reading | 2022 |  |
| Isolated single sound lip-reading using a frame-based camera and event-based camera | 2022 |  |
| End-to-end Neuromorphic Lip Reading | 2023 |  |
| Isolated single sound lip-reading using a frame-based camera and event | 2023 |  |
| LIPSFUS: A neuromorphic dataset for audio-visual sensory fusion of lip reading | 2023 |  |

## fmri-language-decoder-training-objective

- Table: [`fmri-language-decoder-training-objective.csv`](fmri-language-decoder-training-objective.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of speech or language content (heard, read, imagined or produced words, sentences, phonemes or text) from fMRI, alone or with EEG, first public before 2024-11-27; design compared: the training objective of the decoder (classification into fixed classes; regression to an embedding; encoding-model likelihood over language-model candidates; language-model generation loss; a contrastive brain-to-text term with ranking of candidates). Boundary: visual-stimulus decoders, neuroscience analyses without a content decoder, vocal-tract MRI, reviews and commentaries are excluded; versions of one study count once. Cross-signal precedent: contrastive ranking of perceived speech from MEG and EEG (Defossez et al.).
- Used in: [Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants](../../reviews/optimizing-fmri-data-acquisition-for-decoding-natural-speech-with-limited-participants/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| BrainLLM: Generative Language Decoding from Brain Recordings | 2023 |  |
| Decoding Single and Paired Phonemes Using 7T Functional MRI | 2023 |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2023 |  |
| Modality-Agnostic fMRI Decoding of Vision and Language | 2024 |  |
| Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM | 2024 |  |
| A note on decoding elicited and self-generated inner speech | None |  |
| How Many Bytes Can You Take Out Of Brain-To-Text Decoding? | None |  |
| MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities | None |  |
| Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal mod | None |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding | None |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI | 2024 |  |

## fmri-language-decoder-with-pretrained-language-model

- Table: [`fmri-language-decoder-with-pretrained-language-model.csv`](fmri-language-decoder-with-pretrained-language-model.csv) (7345 slot-filled, 47 pattern match, usual design in 11, 6 read in full)
- Inclusion rule: fMRI decoders of language stimuli (heard, read or imagined words, sentences or stories) whose output is multi-word language: generated word sequences, language-model candidates selected by a brain model, or retrieval of sentences or captions, first public before 2026-01 (prior); 2026-01 to 2027-01 is [concurrent] (target first public 2026-07). Boundary: decoders of image- or video-evoked activity into captions are excluded (non-linguistic stimuli); EEG, MEG and intracranial decoders are excluded; encoding-only and neuroscience studies, commentaries, reviews, theses and datasets are excluded; versions and further reports of one study are merged; works the target cites are screened by the same rule.
- Used in: [The Capacity of Thought: Benchmarking Llama 3.2 in Semantic fMRI Neural Language Decoding and Improving the Huth Encoding-Model Baseline](../../reviews/the-capacity-of-thought-benchmarking-llama-3-2-in-semantic-fmri-neural-language-decoding-and-improvi/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Language Reconstruction with Brain Predictive Coding from fMRI Data | 2026 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| BrainLLM: Generative Language Decoding from Brain Recordings | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| Modality-Agnostic fMRI Decoding of Vision and Language | 2024 |  |
| MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities |  |  |
| Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM | 2024 |  |
| How Many Bytes Can You Take Out Of Brain-To-Text Decoding? |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants | 2025 |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2023 |  |
| Semantic language decoding across participants and stimulus modalities | 2025 |  |
| Decoding concept representations in aphasia after stroke | 2025 |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |

## fmri-text-decoder-voxel-feature-reduction

- Table: [`fmri-text-decoder-voxel-feature-reduction.csv`](fmri-text-decoder-voxel-feature-reduction.csv) (7345 slot-filled, 47 pattern match, usual design in 8, 4 read in full)
- Inclusion rule: fMRI decoders of language stimuli (heard, read or imagined words, sentences or stories) whose output is multi-word language (generated word sequences, language-model candidates selected by a brain model, or retrieval of sentences), the population of the published fMRI language-decoder table, versions merged. Design compared: how voxels are reduced to the feature vector that enters the decoder: atlas ROI means (the target), PCA, voxel selection or voxel subsets, a learned encoder over the full volume, or atlas-grouped voxels with learned per-ROI layers. Boundary: image- or video-evoked captioning, EEG, MEG and intracranial decoders are excluded; ROI subsets used only for analysis do not count as the decoder input; works the target cites are screened by the same rule (Pereira et al. 2018 is not in the collection and is not classified). prior = first public before 2025-11; [concurrent] 2025-11 to 2026-11 (target first public 2026-05, CMCL 2026 proceedings); [later] after 2026-11.
- Used in: [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../../reviews/brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Language Reconstruction with Brain Predictive Coding from fMRI Data | 2026 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| BrainLLM: Generative Language Decoding from Brain Recordings | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| Modality-Agnostic fMRI Decoding of Vision and Language | 2024 |  |
| MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities |  |  |
| Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM | 2024 |  |
| How Many Bytes Can You Take Out Of Brain-To-Text Decoding? |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants | 2025 |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2023 |  |
| Semantic language decoding across participants and stimulus modalities | 2025 |  |
| Decoding concept representations in aphasia after stroke | 2025 |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |

## fmri-viewed-image-caption-decoder-modality-fusion

- Table: [`fmri-viewed-image-caption-decoder-modality-fusion.csv`](fmri-viewed-image-caption-decoder-modality-fusion.csv) (7345 slot-filled, 15 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: fMRI decoders whose output is free text (captions or sentences) describing viewed natural images or videos, scored against reference descriptions. Prior = first public before 2024-11; [concurrent] 2024-11 to 2025-11 (target first public 2025-05); [later] after 2025-11. Boundary: decoders of read or heard language (Pereira, story listening) are excluded; retrieval or pairwise identification without generated text is excluded; EEG, MEG and intracranial decoders, audio-visual speech recognisers, reviews and datasets are excluded; versions of one study are merged; works the target cites under brain captioning are screened by the same rule and labelled from the target and UMBRAE descriptions where not in the collection.
- Used in: [Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing](../../reviews/decoding-the-multimodal-mind-generalizable-brain-to-text-translation-via-multimodal-alignment-and-adaptive-routing/)

| Paper | Year | Evidence |
| --- | --- | --- |
| MIND FORMER : S EMANTIC ALIGNMENT OF MULTI - SUBJECT F MRI FOR BRAIN DECODING | 2024 |  |
| BrainChat: Decoding Semantic Information from fMRI using Vision-language Pretrained Models | 2024 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| From Sight to Insight: A Multi-task Approach with the Visual Language Decoding Model | 2024 |  |
| Mind Captioning: Evolving descriptive text of mental content from human brain activity | 2025 |  |
| High-resolution image reconstruction with latent diffusion models from human brain activity | 2022 |  |
| Brain captioning: Decoding human brain activity into images and text | 2023 |  |
| UniBrain: Unify image reconstruction and captioning all in one diffusion model from human brain activity | 2023 |  |
| OneLLM: One framework to align all modalities with language | 2023 |  |
| UMBRAE: Unified Multimodal Brain Decoding | 2024 |  |
| MindEye2: Shared-Subject Models Enable fMRI-To-Image With 1 Hour of Data | 2024 |  |
| Neuro-Vision to Language: Enhancing Brain Recording-based Visual Reconstruction and Language Interaction | 2024 |  |
| MindSemantix: Deciphering Brain Visual Experiences with a Brain-Language Model | 2024 |  |
| MindGPT: Interpreting What You See with Non-invasive Brain Recordings | 2023 |  |

## fmri-viewed-scene-text-decoder-representation

- Table: [`fmri-viewed-scene-text-decoder-representation.csv`](fmri-viewed-scene-text-decoder-representation.csv) (7345 slot-filled, 28 pattern match, usual design in 11, 5 read in full)
- Inclusion rule: Decoders that generate or select natural-language text describing visual stimuli (images or video) from fMRI recorded while the participant views them, including a viewing condition tested by a decoder trained on another modality. Boundary: image reconstruction with no text output, stimulus-identity retrieval with no text output, voxel-selectivity captioning (BrainSCUBA), listening-only, reading-only, imagery-only and inner-speech decoders, surveys and non-decoding fMRI studies are excluded; versions of one study count once; decoders the target cites that lie outside the collection are added with their own arXiv ids.
- Used in: [Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing](../../reviews/brain2text-decoding-model-reveals-the-neural-mechanisms-of-visual-semantic-processing/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Doerig et al., semantic scene descriptions | 2022 |  |
| SDRecon (Takagi and Nishimoto) | 2022 |  |
| BrainCap (Ferrante et al.) | 2023 |  |
| DreamCatcher (Chatterjee and Samanta) | 2023 |  |
| UniBrain (Mai and Zhang) | 2023 |  |
| OneLLM (Han et al.) | 2023 |  |
| MindEye2 (Scotti et al.) | 2024 |  |
| UMBRAE (Xia et al.) | 2024 |  |
| Neuro-Vision to Language (Shen et al.) | 2024 |  |
| MIND FORMER : S EMANTIC ALIGNMENT OF MULTI - SUBJECT F MRI FOR BRAIN DECODING | 2024 |  |
| MindSemantix (Ren et al.) | 2024 |  |
| BrainChat: Decoding Semantic Information from fMRI using Vision-language Pretrained Models | 2024 |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| EmoMind: Decoding Affective Captions from Human Brain fMRI | 2026 |  |
| BrainJanus: A Unified Model for Understanding and Generation across Brain, Vision, and Language | 2026 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| doi-10.1038-s41593-023-01304-9 |  |  |
| From Sight to Insight: A Multi-task Approach with the Visual Language Decoding Model | 2024 |  |
| Mind Captioning: Evolving descriptive text of mental content from human brain activity | 2025 |  |
| Semantic language decoding across participants and stimulus modalities | 2025 |  |

## fnirs-language-decoder-training-objective

- Table: [`fnirs-language-decoder-training-objective.csv`](fnirs-language-decoder-training-objective.csv) (7345 slot-filled, 45 pattern match, usual design in 7, 5 read in full)
- Inclusion rule: Decoders of language content (words, sentences, speech segments, phonemes, or semantic categories of words) from fNIRS or diffuse optical signals, alone or combined with EEG, under any task (perceived, imagined, covert or overt), including decoders the target cites that are outside the collection; first public before 2026-04 for the prior population; versions and further reports (thesis, journal) of one study merged. Excluded: reviews, datasets without a decoder, group-level activation or connectivity studies, attention decoding, environmental-sound or movie-clip identification, motor or mental-arithmetic BCIs, and binary communication via non-language mental tasks. Design compared: the decoder's training objective, either classification into fixed classes, regression onto a pretrained embedding (ridge or MSE), similarity-based matching without a trained regressor, or contrastive alignment to embeddings.
- Used in: [Towards semantic reconstruction of individual words from fNIRS using CLIP loss](../../reviews/towards-semantic-reconstruction-of-individual-words-from-fnirs-using-clip-loss/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Online classification of imagined speech using functional near-infrared spectroscopy signals |  |  |
| MindGPT: Advancing Human-AI Interaction with Non-Invasive fNIRS-Based Imagined Speech Decoding |  |  |
| MindSpeech: Continuous Imagined Speech Decoding using High-Density fNIRS and Prompt Tuning for Advanced Human-AI Interaction |  |  |
| Towards Semantic Reconstruction of Individual Words from fNIRS Using CLIP Loss | 2026 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface | 2018 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |
| Speech Recognition via fNIRS Based Brain Signals. | 2018 |  |
| Decoding semantic representations from functional near-infrared spectroscopy signals | 2018 |  |
| Brain decoding using fNIRS | 2021 |  |
| A bimodal deep learning architecture for EEG-fNIRS decoding of overt and imagined speech | 2021 |  |
| Decoding of semantic categories of imagined concepts of animals and tools in fNIRS | 2021 |  |
| Semantic reconstruction from fNIRS using recurrent neural networks | 2025 |  |

## generative-text-decoder-vsr

- Table: [`generative-text-decoder-vsr.csv`](generative-text-decoder-vsr.csv) (7345 slot-filled, 740 pattern match, usual design in 131, 2 read in full)
- Inclusion rule: Visual or audio-visual speech recognition (text output from lip video or lip event streams) and the decoders they use. The design compared is the text decoder: CTC, attention encoder-decoder, hybrid CTC/attention, LLM decoder, or an iterative generative decoder (diffusion, flow matching) that produces the transcript. Boundary: diffusion or flow models that generate speech audio or lip video (video-to-speech, data synthesis such as LipGen or SynthVSR) are not text decoders and count under their recognizer; versions of one study count once.
- Used in: [CIF-Query Bridging for Audio-Native ASR Transfer to Visual Speech Recognition](../../reviews/cif-query-bridging-for-audio-native-asr-transfer-to-visual-speech-recognition/), [From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition](../../reviews/from-hype-to-insight-rethinking-large-language-model-integration-in-visual-speech-recognition/), [Large Language Models are Strong Audio-Visual Speech Recognition Learners](../../reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners/), [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../../reviews/lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/), [MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens](../../reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens/), [Speech Recognition Models are Strong Lip-readers](../../reviews/speech-recognition-models-are-strong-lip-readers/)

## grid-cmlr-lipreading-front-end-attention

- Table: [`grid-cmlr-lipreading-front-end-attention.csv`](grid-cmlr-lipreading-front-end-attention.csv) (7345 slot-filled, 104 pattern match, usual design in 36, 7 read in full)
- Inclusion rule: Text-output lip-reading decoders (visual-only, or audio-visual with lip video at test) that report a result on GRID or CMLR sentences, classified by whether an attention module re-weights channels, pixels or frames inside the visual front-end before the sequence model: channel attention (squeeze-and-excitation or CBAM-style), a spatial or spatio-temporal attention mask, frame weighting, or none. Boundary: attention only in the decoder (encoder-decoder alignment) or audio-visual fusion does not count; attention tested only on word-level benchmarks does not count; synthesis, enhancement, perception studies, surveys and dataset descriptions are excluded; versions merged by title; studies the target cites are included even without source text in the collection. Dated against 2026-01 (prior before 2025-07-27; [concurrent] 2025-07-27 to 2026-07-27).
- Used in: [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../../reviews/a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/), [Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments](../../reviews/hybrid-attention-mechanisms-in-3d-cnn-for-noise-resilient-lip-reading-in-complex-environments/), [MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading](../../reviews/ma-lipnet-multi-dimensional-attention-networks-for-robust-lipreading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition | 2026 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training (Wand & Schmidhuber) |  |  |
| LCANet: End-to-End Lipreading with Cascaded Attention-CTC |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers |  |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire |  |  |
| DualLip: A System for Joint Lip Reading and Generation |  |  |
| SimulLR: Simultaneous Lip Reading Transducer with Attention-Guided Adaptive Memory |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization |  |  |
| JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition |  |  |
| Learning Speaker-Invariant Visual Features for Lipreading |  |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance | 2025 |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance |  |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment | 2026 |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment |  |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human–Robot Interaction on Edge Hardware |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| A TensorFlow-Powered Visual Speech Recognition Model for Improving Educational Accessibility | 2024 |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading | 2023 |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition | 2026 |  |
| Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments | 2025 |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading | 2019 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience | 2026 |  |
| Lipreading with Long Short-Term Memory | 2016 |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading | 2019 |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing | 2011 |  |
| Text Extraction and Translation Through Lip Reading using Deep Learning | 2024 |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers | 2020 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| Lip reading of Sentence with combined model of long short-term memory network and temporal convolutional network | 2023 |  |
| Lip2Text: Sentence-Level Lipreading on English Speakers Using the Deep Learning Approach | 2024 |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks | 2025 |  |
| Lip Reading Using Convolutional Neural Networks | 2025 |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features | 2020 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition | 2021 |  |
| A Novel Task-Oriented Approach Toward Automated Lip-Reading System Implementation | 2021 |  |
| Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture | 2025 |  |
| Speaker-adaptive Lip Reading with User-dependent Padding | 2022 |  |
| A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition | 2026 |  |
| A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms | 2026 |  |
| A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms | 2026 |  |
| AI for Silent Speech Recognition ( Lip Reading AI ) | 2025 |  |
| Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture | 2025 |  |
| LIP READING MODEL - CONVERT SILENT VIDEO TO TEXT | 2025 |  |
| LIP READING MODEL – CONVERT SILENT VIDEO TO TEXT | 2025 |  |
| Silent2Sound: Visual-to-Sound Audio Speech Reconstruction Using Lip-Reading AI | 2026 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| isca-barker07_avsp |  |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| An audio-visual speech recognition framework based on articulatory features | 2007 |  |
| isca-gan07_avsp |  |  |
| isca-gergen16_interspeech |  |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading |  |  |
| isca-shao06_interspeech |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| isca-wand17_interspeech |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks | 2026 |  |
| Lip Reading Using Convolutional Neural Networks | 2025 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features | 2020 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| E-commerce Video & Content Understanding via Vision: A Comprehensive Study on Lip Reading and Visual Speech Recognition for Enhanced Shopping Experience | 2026 |  |
| LipSyncLite: An Efficient Lip-movement-based Visual Speech Recognition | 2026 |  |
| LipSyncLite - An Efficient Lip-movement-based Visual Speech Recognition | 2026 |  |
| Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese (LipCH-Net) | 2019 |  |
| LCSNet: End-to-End Lipreading with Channel-Aware Feature Selection (ACM TOMM) | 2022 |  |
| CALLip: Lipreading using Contrastive and Attribute Learning (ACM MM 2021) | 2021 |  |

## grid-sentence-lipreading-network-family

- Table: [`grid-sentence-lipreading-network-family.csv`](grid-sentence-lipreading-network-family.csv) (7345 slot-filled, 93 pattern match, usual design in 14, 7 read in full)
- Inclusion rule: GRID text-output lip-reading decoders (visual-only, or audio-visual with lip video at test), first public 2016-01 to 2025-05 (prior to the target, first public 2025-12; [concurrent] 2025-06 to 2026-06), each labelled by the method passage that defines its recognition network: 3D-convolution front-end (3D, (2+1)D or 3D-plus-2D stack) followed by a bidirectional recurrent back-end (BiLSTM or BiGRU) trained with CTC (alone or with attention), or another design. Boundary: speech synthesis, enhancement, studies that only mention GRID, the Lombard GRID corpus and pre-2016 HMM systems are excluded; versions merged; word-level GRID classifiers, HMM recognisers and audio-visual recognisers that output text stay in; the population is the GRID decoder set of the topic table M12/grid-sentence-lipreading-protocol (33 decoders to 2024-07) extended to 2025-05.
- Used in: [Lip Reading Model – Convert Silent Video to Text](../../reviews/lip-reading-model-convert-silent-video-to-text/), [Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture](../../reviews/vision-based-silent-speech-recognition-using-hybrid-3d-cnn-and-bi-lstm-architecture/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  |  |
| LCANet: End-to-End Lipreading with Cascaded Attention-CTC |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors |  |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition |  |  |
| DualLip: A System for Joint Lip Reading and Generation |  |  |
| LipType: A Silent Speech Recognizer Augmented with an Independent Repair Model |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Lip2Text: Sentence-Level Lipreading on English Speakers Using the Deep Learning Approach | 2024 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks | 2022 |  |
| LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models |  |  |
| Real-Time Lip Reading and Speech Synthesis Using CTC-CNN-BiLSTM Networks with Flask Deployment | 2024 |  |
| Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments | 2025 |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| isca-gergen16_interspeech |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training (Wand & Schmidhuber) |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading | 2019 |  |
| FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire |  |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features | 2020 |  |
| SimulLR: Simultaneous Lip Reading Transducer with Attention-Guided Adaptive Memory |  |  |
| Two-stage visual speech recognition for intensive care patients | 2023 |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Research on a Lip Reading Algorithm Based on Efficient-GhostNet | 2023 |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| A Novel Task-Oriented Approach Toward Automated Lip-Reading System Implementation | 2021 |  |
| Lip reading of Sentence with combined model of long short-term memory network and temporal convolutional network | 2023 |  |
| doi-10.54105-ijdm.a1632.04010524 |  |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| LipSyncNet: A Novel Deep Learning Approach for Visual Speech Recognition in Audio-Challenged Situations | 2024 |  |

## handwriting-bci-trajectory-decoder

- Table: [`handwriting-bci-trajectory-decoder.csv`](handwriting-bci-trajectory-decoder.csv) (7345 slot-filled, 32 pattern match, usual design in 2, 3 read in full)
- Inclusion rule: Decoders that turn recorded neural activity (any signal: intracortical, ECoG, EEG) during attempted or imagined handwriting into characters, text or pen trajectories, first public before 2024-01 (target first public 2024-07 as a medRxiv preprint: prior before 2024-01, [concurrent] 2024-01 to 2025-01, [later] after 2025-01). Reviews, surveys, typing and speech decoders and non-neural work are excluded; versions of one study count once. Design compared: the decoder's training objective and output: point-wise regression of pen kinematics, alignment-free sequence loss (CTC) for characters, or a loss tolerant to shape and time distortion for continuous trajectories. Boundary: DTW-based losses in speech decoders (Rabbani et al., ECoG voice activity, 2024-08) are named, not counted.
- Used in: [Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication](../../reviews/decoding-handwriting-trajectories-from-intracortical-brain-signals-for-brain-to-text-communication/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication |  |  |
| Generalizable, real-time neural decoding with hybrid state-space models | 2025 |  |
| Handwriting Imagery EEG Classification based on Convolutional Neural Networks |  |  |
| Low-Latency Neural Inference on an Edge Device for Real-Time Handwriting Recognition from EEG Signals | 2025 |  |
| Cortical representation of multidimensional handwriting movement and implications for neuroprostheses | 2026 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| Neural Spelling: A Spell-Based BCI System for Language Neural Decoding | 2026 |  |
| Temporal-spatial cross attention network for recognizing imagined characters | 2024 |  |
| Human motor cortex encodes complex handwriting through a sequence of stable neural states | 2025 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs | 2026 |  |
| An EEG dataset for handwriting imagery decoding of Chinese character strokes and Pinyin single vowels | 2026 |  |
| Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition | 2026 |  |
| Online recognition of handwritten characters from scalp-recorded brain activities during handwriting | 2021 |  |
| Handwritten character classification from EEG through continuous kinematic decoding | 2024 |  |
| Tripathi et al., IEEE Trans. Instrum. Meas. 73:2515313 (2024) | 2024 |  |
| Ding et al., Research Square preprint 5350539 (2024) | 2024 |  |
| Jiang et al., arXiv 2501.17489 (2025) | 2025 |  |

## heard-speech-reconstruction-target-representation

- Table: [`heard-speech-reconstruction-target-representation.csv`](heard-speech-reconstruction-target-representation.csv) (7345 slot-filled, 64 pattern match, usual design in 24, 4 read in full)
- Inclusion rule: Studies whose ledger text names intracranial or auditory-cortex recordings, a listening or perception condition, an acoustic representation (spectrogram, temporal modulation, envelope or vocoder features) and reconstruction, decoding or synthesis. The design of interest is the acoustic representation that the decoder reconstructs from neural activity during heard speech: auditory/linear spectrogram, temporal-modulation energy, envelope only, or vocoder parameters. Boundary: production-only synthesis studies and encoding-only studies admitted by the pattern are counted but are not heard-speech reconstruction; full-text design regexes overlap and are upper bounds; versions of one study count once.
- Used in: [Reconstructing Speech from Human Auditory Cortex](../../reviews/reconstructing-speech-from-human-auditory-cortex/), [Reconstructing voice identity from noninvasive auditory cortex recordings](../../reviews/reconstructing-voice-identity-from-noninvasive-auditory-cortex-recordings/), [Towards reconstructing intelligible speech from the human auditory cortex](../../reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex/)

## heterogeneous-electrode-configuration-input

- Table: [`heterogeneous-electrode-configuration-input.csv`](heterogeneous-electrode-configuration-input.csv) (7345 slot-filled, 98 pattern match, usual design in 25, 2 read in full)
- Inclusion rule: Speech or language decoders from neural or muscle signals (EEG, MEG, ECoG, sEEG, EMG) that train one model on recordings whose channel count or electrode layout differs across participants, devices or datasets, by mapping channels into a shared space (sensor-position spatial attention or coordinate embeddings, per-subject or per-layout input layers, graph models over electrodes, channel tokens, or a common channel subset). Boundary: a model trained and tested on one fixed montage is excluded even when pooled over subjects; channel-subset selection within one array is excluded; auditory-attention and non-speech EEG models are excluded when read; versions of one study count once.
- Used in: [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../../reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/), [Towards Unified Neural Decoding with Brain Functional Network Modeling](../../reviews/towards-unified-neural-decoding-with-brain-functional-network-modeling/), [Transformer-based neural speech decoding from surface and depth electrode signals](../../reviews/transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals/)

## homophene-disambiguation-in-lip-reading

- Table: [`homophene-disambiguation-in-lip-reading.csv`](homophene-disambiguation-in-lip-reading.csv) (7345 slot-filled, 128 pattern match, usual design in 24, 3 read in full)
- Inclusion rule: Lip-reading decoders (word or sentence level, video only at test) whose ledger names homophenes, visemes, visually similar words or one-to-many mapping; classified by the full-text mechanism named for the ambiguity: multi-head memory, audio memory, viseme intermediate units, language model, audio supervision. Boundary: full-text counts are mentions (pattern match, upper bounds, related work included); surveys, datasets and perception studies excluded from the dated population; versions count once.
- Used in: [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../../reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/)

## imagined-speech-eeg-attention-branch-fusion

- Table: [`imagined-speech-eeg-attention-branch-fusion.csv`](imagined-speech-eeg-attention-branch-fusion.csv) (7345 slot-filled, 55 pattern match, usual design in 5, 11 read in full)
- Inclusion rule: Scalp-EEG classifiers of imagined, inner or covert speech that contain an attention or transformer layer, labelled by how temporal and spatial information meet: one stream with attention after convolution, separate branches fused by sum or concatenation, or branches coupled by cross-attention. Boundary: attention terms only in related work or references do not count; heard-speech regression, EEG-to-text, intracranial and MEG decoders, reviews and theses are excluded; versions count once. Dated against 2025-10 at month granularity (prior before 2025-04; FAST, 2025-04-02, is concurrent by month and 21 days outside the window by day). A design with the same coupling outside the population (TSCA-Net, intracortical) is named as the cross-signal precedent.
- Used in: [STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition](../../reviews/stcca-spatial-temporal-coupled-cross-attention-through-hierarchical-network-for-eeg-based-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| EEG-Transformer | 2021 |  |
| ADNN (version of arxiv-2112-06922-adnn) | 2021 |  |
| Chisco | 2024 |  |
| EDoRA adapters on EEG Conformer | 2024 |  |
| FAST | 2025 |  |
| STCCA (target) | 2025 |  |
| Pretraining Large Brain Language Model for Active BCI: Silent Speech | 2025 |  |
| CAM-Net | 2025 |  |
| EEG-based Speech Decoding Based on Multi-mode Joint Modeling | 2025 |  |
| EEGNet vs spectro-temporal Transformer | 2025 |  |
| EEG imagined speech preprocessing and deep learning classification | 2026 |  |
| Silent EEG classification using cross-fusion adaptive graph convolution network (Li et al., BSPC 2024; reference 11 of the target) | 2024 |  |
| Decoding Bilingual EEG Signals With Complex Semantics Using Adaptive Graph Attention Convolutional Network (Li et al., IEEE TNSRE 2024; reference 12 of the target) | 2024 |  |
| Datta et al. 2021, convolutional attention network for silently spoken words | 2021 |  |
| Stochasticity as a solution for overfitting (Radwan et al.) | 2025 |  |
| CBraMod | 2024 |  |

## imagined-speech-eeg-connectivity-feature-decoder

- Table: [`imagined-speech-eeg-connectivity-feature-decoder.csv`](imagined-speech-eeg-connectivity-feature-decoder.csv) (7345 slot-filled, 21 pattern match, usual design in 3, 1 read in full)
- Inclusion rule: Scalp-EEG imagined, covert or inner speech decoders that feed connectivity estimators (coherence, DTF, PDC, transfer entropy, Granger causality, phase locking or phase lag) to the decoder, any date, from the slot-record term pattern and a term search over all source texts (reference lists removed). Boundary: connectivity reported only as analysis, reviews, fMRI, MEG and intracranial studies excluded; versions once.
- Used in: [Decoding Imagined Speech From EEG Using Transfer Learning](../../reviews/decoding-imagined-speech-from-eeg-using-transfer-learning/), [Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals](../../reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2017 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |

## imagined-speech-eeg-graph-network-decoder

- Table: [`imagined-speech-eeg-graph-network-decoder.csv`](imagined-speech-eeg-graph-network-decoder.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of imagined, inner, covert or unspoken speech from scalp EEG whose classifier uses an electrode graph: graph signal processing or graph learning features, connectivity-network features, or learned graph convolution or graph attention; any date, from the slot-record keyword pattern and a main-text keyword search. prior = first public before 2025-10-16; [concurrent] 2025-10-16 to 2026-10-16 (target published online 2026-04-16, no earlier version found); [later] after 2026-10-16. Boundary: connectivity reported only as analysis, reviews and surveys, intracranial, MEG and fMRI decoders, perception or attention decoding, and lip-reading graph networks excluded; versions merged by title. Design compared: how the graph enters the decoder (graph-derived features to a conventional classifier, versus learned graph convolution or attention), and whether the graph is coarsened into a hierarchy.
- Used in: [Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model](../../reviews/constructing-differential-entropy-feature-graphs-with-prior-knowledge-for-inner-speech-eeg-analysis/), [Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding](../../reviews/subject-invariant-dynamic-graph-modeling-for-cross-subject-eeg-imagined-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals | 2024 |  |
| Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model | 2026 |  |
| Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques |  |  |
| Classification of Imagined Speech Signals Using Functional Connectivity Graphs and Machine Learning Models | 2024 |  |
| Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding | 2026 |  |

## imagined-speech-eeg-hilbert-huang-time-frequency-features

- Table: [`imagined-speech-eeg-hilbert-huang-time-frequency-features.csv`](imagined-speech-eeg-hilbert-huang-time-frequency-features.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include scalp-EEG decoders that classify imagined, covert, inner, unspoken or subvocalized speech units (vowels, syllables, words, rhythms) and report a classification result; classify each by its feature family: (A) empirical mode decomposition or Hilbert spectrum (Hilbert-Huang transform), (B) band envelopes or Fourier/band-pass waveforms with template or matched-filter matching, (C) spatial filters such as common spatial patterns with a classifier, (D) other hand-crafted features with HMM, kNN, SVM or LDA, (E) learned deep features. Boundary: reviews, datasets without a decoder, perception-only and overt-only studies, non-speech imagery (imagined beats, motor imagery) are excluded; versions merged by title; every decoder the target cites is decided, and priors the collection lacks are added from their own text or abstract.
- Used in: [EEG classification of imagined syllable rhythm using Hilbert spectrum methods](../../reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods/)

## imagined-speech-eeg-metaheuristic-feature-and-channel-selection

- Table: [`imagined-speech-eeg-metaheuristic-feature-and-channel-selection.csv`](imagined-speech-eeg-metaheuristic-feature-and-channel-selection.csv) (7345 slot-filled, 167 pattern match, usual design in 34, 7 read in full)
- Inclusion rule: Scalp-EEG decoders of imagined, covert or inner speech content (closed-set classification or synthesis), first public before 2024-10 (prior; target first public 2025-04, [concurrent] 2024-10 to 2025-10, [later] after), from the ledger population of the published M06 imagined-speech-eeg-word-classification table (167 unique) plus every imagined-speech decoder the target cites. Excluded: reviews, datasets without a decoding result, neural analyses without a decoder, subject identification, speech-activity detection, synthetic data, intracranial recordings; versions merged by title. Design compared (M05 and M06): whether channels or features are chosen by a search scored on classifier accuracy (wrapper or metaheuristic: genetic algorithm, particle swarm, grey wolf, sequential forward or backward search) rather than fixed, chosen a priori, or ranked by a filter or embedded criterion. Design compared (M12): whether segments or trials used for testing are kept out of training and out of feature or channel selection.
- Used in: [Feature Generation with Genetic Algorithms for Imagined Speech Electroencephalogram Signal Classification](../../reviews/feature-generation-with-genetic-algorithms-for-imagined-speech-eeg-signal-classification/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The Performance of a Lip-Sync Imagery Model... (Naebi & Feng) | 2023 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI | 2024 |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder |  |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals | 2022 |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| Inner speech recognition through electroencephalographic signals |  |  |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech |  |  |
| NeuroTalk: Towards Voice Reconstruction from EEG during Imagined Speech | 2023 |  |
| Towards Voice Reconstruction from EEG during Imagined Speech |  |  |
| Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models |  |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG | 2023 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG |  |  |
| Neural Speech Embeddings for Speech Synthesis Based on Deep Generative Networks |  |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques |  |  |
| Exploring inter-trial coherence for inner speech classification in EEG-based brain-computer interface |  |  |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Towards Voice Reconstruction from EEG during Imagined Speech | 2023 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI |  |  |
| Imagined Speech Classification Using EEG and Deep Learning |  |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making It Reproducible | 2022 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| A hybrid neural network based on the small-world network for inner speech recognition | 2024 |  |
| Preliminary study for intonation classification of imagined speech for brain-computer interface applications | 2022 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG | 2023 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG |  |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Linguistic representation of vowels in speech imagery EEG | 2022 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted | 2023 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks | 2019 |  |
| Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts | 2019 |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| Ensemble-based feature engineering mechanism to decode imagined speech from brain signals | 2024 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Decoding Imagined Speech and Computer Control using Brain Waves | 2019 |  |
| Speech Imagery Classification using Length-Wise Training based on Deep Learning | 2020 |  |
| Toward asynchronous EEG-based BCI: Detecting imagined words segments in continuous EEG signals | 2021 |  |
| A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech | 2016 |  |
| Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features | 2017 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset | 2020 |  |
| Training a Covert Speech Brain-Computer Interface Through the Passive Perception of Speech | 2022 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables | 2024 |  |
| Adaptive LDA classifier enhances real-time control of an EEG Brain-computer interface | 2023 |  |
| Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface | 2025 |  |

## imagined-speech-eeg-metric-learning-encoder

- Table: [`imagined-speech-eeg-metric-learning-encoder.csv`](imagined-speech-eeg-metric-learning-encoder.csv) (7345 slot-filled, 377 pattern match, usual design in 30, 3 read in full)
- Inclusion rule: Decoders that classify imagined, covert or inner speech from scalp EEG into a closed set (words, phrases, syllables, vowels or commands), first public up to the target's concurrent window (2022-01); design compared is the training objective of the feature encoder: pair- or triplet-based metric learning (Siamese contrastive, triplet, prototypical) versus class-prediction training (cross-entropy networks) or hand-crafted features with a shallow classifier. Boundary: intracranial, MEG, fMRI and fNIRS-only studies, perception-only decoding, reviews, datasets without a decoder and non-decoding analyses are excluded; versions count once.
- Used in: [Classification of Imagined Speech Using Siamese Neural Network](../../reviews/classification-of-imagined-speech-using-siamese-neural-network/), [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../../reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Brain wave recognition of words | 1997 |  |
| doi-10.1088-1741-2560-7-4-046006 | 2010 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech | 2016 |  |
| ICA-Based Imagined Conceptual Words Classification on EEG Signals | 2017 |  |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding | 2017 |  |
| doi-10.1088-1741-2552-aa8235 | 2017 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages | 2018 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG | 2019 |  |
| Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts | 2019 |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning | 2019 |  |
| Decoding Imagined Speech and Computer Control using Brain Waves | 2019 |  |
| Classify Imaginary Mandarin Tones with Cortical EEG Signals | 2020 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset | 2020 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning | 2020 |  |
| A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task | 2020 |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG | 2020 |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks | 2020 |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| Classification of Imagined Speech Using Siamese Neural Network | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques | 2020 |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition | 2020 |  |
| Design of an EEG-based Drone Swarm Control System using Endogenous BCI Paradigms | 2020 |  |
| Speech Imagery Classification using Length-Wise Training based on Deep Learning | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG | 2021 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| Towards Natural Brain-Machine Interaction using Endogenous Potentials based on Deep Neural Networks | 2021 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods | 2021 |  |
| Decoding Imagined Speech From EEG Using Transfer Learning | 2021 |  |
| Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network | 2021 |  |
| Decoding High-level Imagined Speech using Attention-based Deep Neural Networks | 2021 |  |
| Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions | 2021 |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |

## imagined-speech-eeg-self-attention-decoder

- Table: [`imagined-speech-eeg-self-attention-decoder.csv`](imagined-speech-eeg-self-attention-decoder.csv) (7345 slot-filled, 167 pattern match, usual design in 22, 5 read in full)
- Inclusion rule: Scalp-EEG decoders that classify imagined, covert or inner speech into a closed set of words, syllables or commands and report accuracy; the design compared is the decoder family: hand-crafted features with a shallow classifier, a convolutional or recurrent network, or a network with a self-attention, multi-head attention or transformer layer. Boundary: an attention or transformer term in related work or the reference list does not count; overt-only, perception-only, MEG and intracranial studies, reviews and datasets without a decoding result are excluded; versions count once. Counterexamples outside the population (EEG speech decoders of spoken or heard speech) are searched separately and named.
- Used in: [Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer](../../reviews/decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer/), [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../../reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/)

## imagined-speech-eeg-word-classification

- Table: [`imagined-speech-eeg-word-classification.csv`](imagined-speech-eeg-word-classification.csv) (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- Inclusion rule: Studies that classify imagined, covert or inner speech from scalp EEG into a closed set of words, syllables or commands and report accuracy. Boundary: overt-only EEG, EEG-plus-EMG fusion where EEG is not reported alone, perception-only decoding and reviews are excluded; intracranial recordings are excluded; versions count once.
- Used in: [A comparison of oscillatory characteristics in covert speech and speech perception](../../reviews/a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/), [DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark](../../reviews/darijaeeg-an-eeg-corpus-of-imagined-and-articulated-speech-in-moroccan-darija-with-a-reproducible-decoding-ben/), [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../../reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/), [Decoding imagined speech with delay differential analysis](../../reviews/decoding-imagined-speech-with-delay-differential-analysis/), [Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts](../../reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts/), [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../../reviews/do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/), [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../../reviews/eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/), [Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals](../../reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals/), [Imagined Speech Classification Using EEG and Deep Learning](../../reviews/imagined-speech-classification-using-eeg-and-deep-learning/), [Pretraining Large Brain Language Model for Active BCI: Silent Speech](../../reviews/pretraining-large-brain-language-model-for-active-bci-silent-speech/), [Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System](../../reviews/toward-practical-bci-a-real-time-wireless-imagined-speech-eeg-decoding-system/), [Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure](../../reviews/transfer-learning-for-covert-speech-classification-using-eeg-hilbert-envelope-and-temporal-fine-/)

## imagined-speech-meg-classification

- Table: [`imagined-speech-meg-classification.csv`](imagined-speech-meg-classification.csv) (7345 slot-filled, 43 pattern match, usual design in 8, 4 read in full)
- Inclusion rule: Studies that decode imagined, covert or inner speech (or contrast it with other conditions) from MEG and report a classification score. Boundary: perceived-speech-only and overt-only MEG decoding are excluded; EEG-only studies are excluded; reviews remain as pattern matches (upper bound); versions of one study count once.
- Used in: [Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech](../../reviews/transfer-learning-from-imagenet-for-meg-based-decoding-of-imagined-speech/)

## imagined-speech-neural-time-frequency-image-cnn

- Table: [`imagined-speech-neural-time-frequency-image-cnn.csv`](imagined-speech-neural-time-frequency-image-cnn.csv) (7345 slot-filled, 309 pattern match, usual design in 13, 3 read in full)
- Inclusion rule: Decoders that classify imagined, covert, inner or internal speech from human electrophysiological recordings (scalp EEG, MEG, ECoG, depth, intracortical); design compared is the decoder input and classifier: time-frequency images (scalograms or spectrograms) fed to a CNN, an ImageNet-pretrained CNN, any CNN, or hand-crafted features with a shallow classifier. Boundary: fMRI and fNIRS, reviews, listening-only or overt-only decoding and analyses without a decoder are excluded; a design term used only in related work does not count; versions once.
- Used in: [Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals](../../reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals/)

## inner-speech-versus-rest-eeg-detection

- Table: [`inner-speech-versus-rest-eeg-detection.csv`](inner-speech-versus-rest-eeg-detection.csv) (7345 slot-filled, 5 pattern match, usual design in 4, 6 read in full)
- Inclusion rule: Trial-, window- or segment-level classifiers that separate inner or imagined speech epochs from non-speech epochs (rest, idle, relaxation, or a non-speech mental task) using scalp EEG or MEG, any decoder. Boundary: word, phoneme or speaker decoding whose only non-speech class is one rest class among many word classes is excluded (it measures word identity); overt-speech-only detectors, intracranial and fNIRS detectors, reviews, dataset descriptors without such a classifier, and neuroscience contrasts without a classifier are excluded; versions merged by title; works the target cites are decided; first-public dates from the earliest version.
- Used in: [Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations](../../reviews/inner-speech-marker-detection-with-eeg-and-possible-extension-to-auditory-verbal-hallucinations/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding Imagined Speech and Computer Control using Brain Waves |  |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques |  |  |
| Toward asynchronous EEG-based BCI: Detecting imagined words segments in continuous EEG signals |  |  |
| Imagined Speech State Classification for Robust Brain-Computer Interface |  |  |
| Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration |  |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations | 2025 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| Single-trial classification of vowel speech imagery using common spatial patterns | 2009 |  |

## inner-speech-yes-no-decoder-features

- Table: [`inner-speech-yes-no-decoder-features.csv`](inner-speech-yes-no-decoder-features.csv) (6960 slot-filled, 7 pattern match, usual design in 3, 2 read in full)
- Inclusion rule: Same population as the M12 topic on yes/no inner-speech decoders (3 distinct prior studies with source text, one group; 2 without source text). Design compared: the feature extractor and classifier, and whether a representation is pretrained on other participants without labels.
- Used in: [Remote optical decoding of inner speech in Broca's area via AI-based speckle pattern analysis](../../reviews/remote-optical-decoding-of-inner-speech-in-broca-s-area-via-ai-based-speckle-pattern-analysis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Online classification of imagined speech using functional near-infrared spectroscopy signals |  |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |

## intermediate-ctc-with-prediction-feedback

- Table: [`intermediate-ctc-with-prediction-feedback.csv`](intermediate-ctc-with-prediction-feedback.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Speech decoders from video, biosignal or neural input (audio-visual recognisers included), any signal, trained with CTC, that attach CTC losses to intermediate layers; design labels: intermediate CTC whose predictions are fed back into later layers (self-conditioning), intermediate CTC without feedback. Usual approach is counted on the nine earlier text decoders of the intracortical T12/T15 recordings (one CTC loss at the final layer or not). Boundary: an auxiliary CTC loss only at the encoder output of a hybrid CTC/attention model, analysis papers and tools are excluded; versions merged by title; prior means first public before 2025-09.
- Used in: [Cross-subject decoding of human neural data for speech brain computer interfaces](../../reviews/cross-subject-decoding-of-human-neural-data-for-speech-brain-computer-interfaces/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Audio-Visual Efficient Conformer for Robust Speech Recognition |  |  |
| The GUA-Speech System Description for CNVSRC Challenge 2023 |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Cross-subject decoding of human neural data for speech Brain Computer Interfaces | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |

## intracortical-attempted-speech-phoneme-encoder

- Table: [`intracortical-attempted-speech-phoneme-encoder.csv`](intracortical-attempted-speech-phoneme-encoder.csv) (7345 slot-filled, 29 pattern match, usual design in 4, 6 read in full)
- Inclusion rule: Phoneme or sentence decoders trained and scored on the T12 attempted-speech recordings (Willett et al. 2023; Brain-to-Text '24 data), any metric, online or offline. Excluded: other participants, inner-speech-only and error-signal analyses, voice synthesis, non-invasive, lip-reading and EEG work, reviews. Versions of one study count once (merged by title). Timing by first-public month against the target (arXiv v1, 2025-06): prior before 2024-12; [concurrent] 2024-12 to 2025-12; [later] after 2025-12. Design compared: the neural encoder: its backbone (GRU, Transformer, state-space), causal or bidirectional, and its input front end (overlapping windows of binned features flattened into the recurrent input, or a per-bin attention tokenizer).
- Used in: [Generalizable, real-time neural decoding with hybrid state-space models](../../reviews/generalizable-real-time-neural-decoding-with-hybrid-state-space-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |

## intracortical-cursor-click-communication-decoder

- Table: [`intracortical-cursor-click-communication-decoder.csv`](intracortical-cursor-click-communication-decoder.csv) (7345 slot-filled, 33 pattern match, usual design in 10, 4 read in full)
- Inclusion rule: Intracortical BCI studies (ledger population: 33 unique studies (46 folders) whose ledger text names an intracortical recording (intracortical, Utah array, microelectrode array) together with cursor, point-and-click, keyboard, typing, text entry, characters per minute, ccpm or grid task); the design compared is the decoder that turns neural activity into text-entry selections: continuous Kalman-family cursor decoder (ReFIT-KF or Kalman filter), discrete click decoder (HMM or LDA state classifier), dwell selection, recurrent-network decoders of characters or words. Boundary: full-text pattern counts with the reference list removed, so related-work mentions and reviews count (upper bound); a study counts under every design it names; the target is included; versions counted once.
- Used in: [High performance communication by people with paralysis using an intracortical brain-computer interface](../../reviews/high-performance-communication-by-people-with-paralysis-using-an-intracortical-brain-computer-interf/)

## intracortical-speech-sequence-decoder-output

- Table: [`intracortical-speech-sequence-decoder-output.csv`](intracortical-speech-sequence-decoder-output.csv) (7345 slot-filled, 151 pattern match, usual design in 7, 10 read in full)
- Inclusion rule: Population: decoders that map the intracortical attempted-speech recordings of participant T12 (Willett et al. 2023 data, released as the Brain-to-Text '24 benchmark) to phoneme, character or word sequences, any architecture, online or offline. Timing by first-public month against the target (arXiv v1, 2026-03): prior before 2025-09, [concurrent] 2025-09 to 2026-09, [later] after 2026-09. Excluded: reviews, perspectives and benchmark-metric papers, voice synthesis, handwriting, typing and cursor decoders, neuroscience or interpretability analyses without a new sentence decoder, isolated phoneme or word classification, ECoG, sEEG, EEG and MEG studies, and intracortical decoders of other participants (T15, T16, T17 and others); versions of one study merged. Design compared (M06): how the decoder emits its output sequence: framewise phoneme, diphone or character outputs trained with CTC, or an autoregressive attention decoder (phonemes or words) conditioned on the encoded sequence; the encoder family (recurrent, Transformer, state-space) is recorded alongside. Boundary: an external language model applied after a CTC decoder does not make the decoder autoregressive.
- Used in: [Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding](../../reviews/decoding-the-decoder-contextual-sequence-to-sequence-modeling-for-intracortical-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| arxiv-2501.09459 |  |  |
| Generalizable, real-time neural decoding with hybrid state-space models | 2025 |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis |  |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Cross-subject decoding of human neural data for speech Brain Computer Interfaces | 2026 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs | 2026 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |

## intracranial-continuous-speech-sequence-decoder

- Table: [`intracranial-continuous-speech-sequence-decoder.csv`](intracranial-continuous-speech-sequence-decoder.csv) (7345 slot-filled, 618 pattern match, usual design in 8, 6 read in full)
- Inclusion rule: Human studies that decode speech content (phonemes, syllables, words, sentences, acoustics or speech activity) from intracranial recordings (ECoG, sEEG, depth or intracortical electrodes) during produced, attempted, imagined or perceived speech; design of interest: how the decoder turns a continuous neural time series into an output sequence: closed-set classification of segmented trials, regression to acoustics, or ASR-style search (HMM/Viterbi over frame likelihoods with an n-gram language model); secondary: whether the feature vector spans several time lags. Boundary: reviews, mapping or encoding studies without a decoder, off-task decoders and scalp-EEG papers matched by the ledger pattern are removed from the population; versions and repeated reports of one experiment count once; usual approach judged on studies first public before 2016-02.
- Used in: [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../../reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/)

## intracranial-imagined-speech-decoder-time-alignment

- Table: [`intracranial-imagined-speech-decoder-time-alignment.csv`](intracranial-imagined-speech-decoder-time-alignment.csv) (7345 slot-filled, 89 pattern match, usual design in 3, 7 read in full)
- Inclusion rule: Human intracranial decoders of imagined, covert or inner speech (pattern as in the published M06/M12 intracranial imagined-speech topics). Design of interest: how the decoder handles trial-to-trial timing variability: time-averaged or fixed-window features, lagged linear model, sequence model (HMM), or explicit temporal alignment (DTW or other warping) inside the classifier. Boundary: DTW used only to align a decoded output with a reference for scoring (Pasley 2012, Martin 2014) is evaluation, not decoder alignment. Population: human intracranial (ECoG, sEEG, depth, intracortical) decoders of imagined, covert or inner speech; excluded are attempted speech decoded from unit firing (Guenther 2009, Brumberg 2011), scalp EEG/MEG, listening-only reconstruction, overt-only studies, analyses without a decoder and reviews; versions count once. Priors: first public before 2015-11; [concurrent] 2015-11 to 2016-11. Pattern-match studies first public up to 2015 (Leuthardt 2011 undated in the ledger, resolved from its text): 8 unique; excluded listening-only (Pasley 2012, Yang 2015), no decoder (Leuthardt 2012 gamma time course), overt-only (Lotte 2015), leaving 4 decoders.
- Used in: [Word pair classification during imagined speech using direct brain recordings](../../reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings/)

## intracranial-imagined-speech-neural-features

- Table: [`intracranial-imagined-speech-neural-features.csv`](intracranial-imagined-speech-neural-features.csv) (7345 slot-filled, 89 pattern match, usual design in 5, 7 read in full)
- Inclusion rule: Human intracranial (ECoG, sEEG, depth, intracortical) studies that decode imagined, covert or inner speech with a trained decoder. Design of interest: the neural feature fed to the decoder (high-gamma or gamma power, low-frequency band power, phase or phase-amplitude/cross-frequency coupling). Boundary: excluded are attempted speech by paralysed participants decoded from unit firing (e.g. Guenther 2009, Brumberg 2011), reviews and viewpoints, listening-only reconstruction, scalp EEG/MEG studies, overt-only studies and analyses without a decoder; versions of one study count once. Priors: first public before 2020-07 (six months before the 2021-01-26 preprint); no candidate from 2020 matched, so the counts equal those for studies first public before 2020.
- Used in: [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../../reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/)

## intracranial-phoneme-inventory-classification

- Table: [`intracranial-phoneme-inventory-classification.csv`](intracranial-phoneme-inventory-classification.csv) (7345 slot-filled, 101 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: Studies whose ledger text names an intracranial signal (ECoG, sEEG, intracortical, Utah array) together with phonemes, vowels, consonants or syllables (the population of the published topic intracranial-speech-unit-classification); the design of interest is the size of the speech-unit class set: the full phoneme inventory of a language (all phonemes, 38-44 classes) versus a small subset of two to six phonemes, vowels or syllables. Boundary: listening-only, mapping-only and review papers matched by the pattern stay in the count (upper bound); a study counts under every design its full text names; versions of one study count once; usual approach judged on studies first public before 2013-11 (more than six months before the target).
- Used in: [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../../reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/), [Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus](../../reviews/decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus/), [Direct classification of all American English phonemes using signals from functional speech motor cortex](../../reviews/direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co/)

## intracranial-speech-classifier-family

- Table: [`intracranial-speech-classifier-family.csv`](intracranial-speech-classifier-family.csv) (7345 slot-filled, 618 pattern match, usual design in 14, 4 read in full)
- Inclusion rule: Setting above; design of interest: the classifier family: assignment of a test trial to the class-mean spatiotemporal template it correlates with best or lies nearest to (nearest centroid, matched filter, no fitted weights) versus a trained discriminative, generative or regression decoder (LDA, SVM, naive Bayes, GMM-HMM, Kalman or linear regression). Boundary: a study counts under the classifier its methods section uses for the reported decoding; template matching used only to identify a reconstructed segment after regression counts as regression. Setting: Human studies that decode produced, attempted or imagined speech from intracranial recordings (ECoG, micro-ECoG, sEEG, intracortical arrays, depth microwires). One population for M05, M06 and M12: the published intracranial-speech-test-partition ledger pattern (intracranial signal and speech unit named in the ledger text, 618 unique studies), restricted to studies first public before 2017-04 and hand-screened by title and method snippet; off-population: reviews, listening/perception studies, mapping studies with no decoder, non-speech BCIs, and decoders whose target is not speech content (communication partner). 2017-04 to 2018-04 is [concurrent]. Design precedents from other signals and tasks (the authors' own hand-gesture decoders) are counted as priors for novelty, as in the published reviews.
- Used in: [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../../reviews/decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/), [High-resolution neural recordings improve the accuracy of speech decoding](../../reviews/high-resolution-neural-recordings-improve-the-accuracy-of-speech-decoding/), [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../../reviews/neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/), [Structured neuronal encoding and decoding of human speech features](../../reviews/structured-neuronal-encoding-and-decoding-of-human-speech-features/)

## intracranial-speech-decoding-target

- Table: [`intracranial-speech-decoding-target.csv`](intracranial-speech-decoding-target.csv) (7345 slot-filled, 618 pattern match, usual design in 1, 2 read in full)
- Inclusion rule: Design of interest: what the decoder outputs and how: closed-set classification of whole words, phoneme or syllable classification, or continuous regression of acoustic or formant parameters. Boundary: design counts are full-text pattern matches (mentions included, upper bounds). Setting (same for M05, M06, M12): human studies that decode produced, attempted or imagined speech from intracranial recordings (ECoG, micro-ECoG, sEEG, intracortical arrays); ledger pattern = the published intracranial-speech-test-partition pattern (intracranial signal and speech unit named in the ledger text). Off-population at the target's time: reviews, listening/perception studies and studies with no decoder. Target first public 2010-09; prior = first public before 2010-03; [concurrent] = 2010-03 to 2011-03; versions of one study count once; two ledger-misdated 2012 papers (pmc-3321121-revspeech, pmc-3342676-gammaev) are later; 18 undated hits are all arXiv 2023 or later.
- Used in: [Decoding spoken words using local field potentials recorded from the cortical surface](../../reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/)

## intracranial-speech-envelope-reconstruction

- Table: [`intracranial-speech-envelope-reconstruction.csv`](intracranial-speech-envelope-reconstruction.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Members of the 30-decoder population (human intracranial acoustic decoders of produced, attempted, mimed or imagined speech, first public before 2025-01), classified by the acoustic quantity the decoder outputs: a time-domain speech envelope or power decoded and scored; spectral bands of the envelope; loudness or envelope inside a richer feature set and not scored separately; other spectral, vocoder, unit or formant targets. Boundary: an envelope used only to segment or align speech does not count; listening-only envelope tracking and channel-wise correlation analyses without a decoder are excluded; versions once. The keyword pattern over the index (intracranial term, envelope, loudness or intensity term, decoding term) is the candidate source only.
- Used in: [Speech Envelope Reconstruction From Stereo EEG in a Speech Production Task](../../reviews/speech-envelope-reconstruction-from-stereo-eeg-in-a-speech-production-task/)

## intracranial-speech-synthesis-acoustic-and-linguistic-pathways

- Table: [`intracranial-speech-synthesis-acoustic-and-linguistic-pathways.csv`](intracranial-speech-synthesis-acoustic-and-linguistic-pathways.csv) (7345 slot-filled, 329 pattern match, usual design in 26, 8 read in full)
- Inclusion rule: Decoders that turn intracranial recordings (ECoG, stereo-EEG, depth or intracortical electrodes) into audible speech, in any speech condition (heard, overt, mimed, attempted or imagined), first public before 2025-03 for the prior count; design compared: how the audio is produced: acoustic features regressed from neural activity and vocoded; decoded text read by a text-to-speech system; text and acoustic outputs decoded in parallel; or decoded linguistic labels merged with an acoustic neural stream into one waveform. Boundary: text-only or class-only decoders with no audio output, reviews, evaluation methods, non-speech sounds and noninvasive or fMRI studies are excluded; versions and repeated reports of one system count once.
- Used in: [High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework](../../reviews/high-fidelity-neural-speech-reconstruction-through-an-efficient-acoustic-linguistic-dual-pathway-fra/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A wireless brain-machine interface for real-time speech synthesis (and two reports of the same system) | 2009-12 |  |
| Reconstructing speech from human auditory cortex | 2012-01 |  |
| Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks | 2015-09 |  |
| EPFL thesis 7740 (spectrogram reconstruction from ECoG) | 2017 |  |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks | 2018-11 |  |
| Speech synthesis from neural decoding of spoken sentences | 2019-04 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019-01 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019-11 |  |
| Formant Space Reconstruction From Brain Activity in Frontal and Temporal Regions | 2019-02 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021-09 |  |
| Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network | 2021-11 |  |
| Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework | 2021-11 |  |
| Speech Production in Intracranial Electroencephalography: iBIDS Dataset | 2022-04 |  |
| Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes | 2022-06 |  |
| Towards naturalistic speech decoding from intracranial brain data | 2022-07 |  |
| Overt speech decoding from cortical activity: a comparison of different linear methods | 2023-06 |  |
| Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models | 2022-07 |  |
| Decoding and synthesizing tonal language speech from brain activity | 2023-06 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023-08 |  |
| Neural2Speech: A Transfer Learning Framework for Neural-Driven Speech Reconstruction (and its 2024 preprint report) | 2023-10 |  |
| BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0 | 2023-12 |  |
| A neural speech decoding framework leveraging deep learning and speech synthesis | 2023-09 |  |
| Towards Decoding Brain Activity During Passive Listening of Speech | 2024-02 |  |
| Subject-Agnostic Transformer-Based Neural Speech Decoding from Surface and Depth Electrode Signals | 2024-03 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2023-12 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024-08 |  |
| Speech Synthesis from Electrocorticogram During Imagined Speech Using a Transformer-Based Decoder | 2024-08 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2023-12 |  |
| Reconstruction of overt speech from Electrocorticographic (ECoG) data using deep neural networks (thesis) | 2025-02 |  |
| MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction | 2025-08 |  |
| Neural hierarchy for coding articulatory dynamics in speech imagery and production | 2025-05 |  |
| Investigating Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026-02 |  |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026-09 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria | 2026 |  |
| Brain2voice 2.0: High-performance voice synthesis brain-computer interface | 2026-06 |  |
| Exploiting EEG-based Gamma-Band Time Frequency Feature in WaveNet Decoder Framework | 2026-08 |  |
| Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026-08 |  |
| Across-speaker articulatory reconstruction from sensorimotor cortex | 2026 |  |

## intracranial-speech-unit-classification

- Table: [`intracranial-speech-unit-classification.csv`](intracranial-speech-unit-classification.csv) (7345 slot-filled, 101 pattern match, usual design in 2, 3 read in full)
- Inclusion rule: Studies whose ledger text names an intracranial signal (ECoG, sEEG, intracortical, Utah array) together with phonemes, vowels, consonants or syllables; the design of interest is whether speech units are decoded from each electrode separately (with the best location reported) or from several electrodes jointly. Boundary: listening-only and review papers matched by the pattern stay in the count (upper bound); word-level intracranial decoders are outside the pattern and are used only as read priors; versions of one study count once; usual approach judged on studies first public before 2011.
- Used in: [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../../reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/), [Neural decoding of single vowels during covert articulation using electrocorticography](../../reviews/neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography/)

## intracranial-speech-unit-nonlinear-network-classifier

- Table: [`intracranial-speech-unit-nonlinear-network-classifier.csv`](intracranial-speech-unit-nonlinear-network-classifier.csv) (7345 slot-filled, 345 pattern match, usual design in 17, 6 read in full)
- Inclusion rule: Human studies that decode produced, attempted or imagined speech content (phonemes, vowels, consonants, syllables, words or continuous speech features) or speech activity from intracranial recordings (ECoG, micro-ECoG, sEEG, intracortical arrays). Design of interest: whether the decoder is a nonlinear neural network (one or more hidden layers) or a linear, probabilistic or template decoder (LDA, SVM, logistic or linear regression, naive Bayes, GMM/HMM, Kalman filter, template correlation). Boundary: listening-only studies, mapping studies without a decoder, reviews and non-speech BCIs are excluded; a study counts under the decoder its methods use for the reported result, and under 'network used' when a network is one of several compared; versions and theses that report the same experiments count once. Population: the record-text population of intracranial signal plus speech-unit terms, screened by title and methods for studies first public before 2017-09 (the 16-study population of the classifier-family topic table, first public before 2017-04, extended to 2017-09, with a 2017-07 thesis merged into two counted studies; plus 6 intracranial speech decoders published at EMBC and absent from the collection, labelled from their abstracts). Prior: first public before 2017-09; [concurrent] 2017-09 to 2018-09; target first public 2018-03 (arXiv v1).
- Used in: [Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex](../../reviews/deep-learning-as-a-tool-for-neural-data-analysis-speech-classification-and-cross-frequency-coupl/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Differential Representation of Articulatory Gestures and Phonemes in Precentral and Inferior Frontal Gyri | 2018 |  |
| doi-10.1016-j.neuroimage.2017.10.011 |  |  |
| Structured neuronal encoding and decoding of human speech features | 2012 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| doi-10.1088-1741-2560-11-3-035015 |  |  |
| doi-10.1088-1741-2560-7-5-056007 |  |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| doi-10.1088-1741-2560-8-4-046028 |  |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Characterization and Decoding of Speech Representations From the Electrocorticogram | 2015 |  |
| doi-10.3389-fnhum.2014.00125 |  |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| doi-10.3389-fnins.2011.00065 |  |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex |  |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech | 2012 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex | 2011 |  |
| Classification of intended phoneme production from chronic intracortic | 2011 |  |
| Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic | 2013 |  |
| Neural decoding of single vowels during covert articulation using | 2014 |  |
| Neural decoding of single vowels during covert articulation using elec | 2014 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| Direct classification of all American English phonemes using signals from functional speech motor cortex | 2014 |  |
| Control of Spoken Vowel Acoustics and the Influence of Phonetic Context in Human Speech Sensorimotor Cortex | 2014 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Human Sensorimotor Cortex Control of Directly Measured Vocal Tract Movements during Vowel Production | 2018 |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex | 2018 |  |
| The influence of prior pronunciations on sensorimotor cortex activity patterns during vowel production | 2018 |  |
| Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG | 2018 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |

## intracranial-spike-field-feature-fusion

- Table: [`intracranial-spike-field-feature-fusion.csv`](intracranial-spike-field-feature-fusion.csv) (7345 slot-filled, 618 pattern match, usual design in 19, 5 read in full)
- Inclusion rule: Setting: Decoders of produced, attempted or imagined speech content from intracranial recordings (ECoG, micro-ECoG, sEEG, intracortical), first public before 2017-10 (target first public 2018-04, Frontiers in Neuroscience; no preprint); 2017-10 to 2018-10 [concurrent]. Population: the published 40-study intracranial population (618 unique studies with keyword matches, each decided; decisions in decisions_high-resolution-neural-recordings-improve-the-accuracy-of-speech-decoding of components/M05/intracranial-speech-electrode-scale.json), cut at the target time: 18 prior studies, plus Blakely et al. 2008 from the target's reference list, 19 in all. Spike and field-potential scales exist only in intracranial recordings, so the population is intracranial; fusion of non-neural channels (for example components/M05/eeg-emg-fusion-speech-decoding.json) is a different design. Design of interest: whether one decoder takes features from more than one signal scale (unit spike counts together with LFP, HLFP, spike band power or ECoG power), and whether the combined decoder is compared with each scale alone on the same trials. Boundary: combining frequency bands within one scale, or electrodes of one type, is not fusion; channel-level fusion of non-neural signals is outside the setting.
- Used in: [Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex](../../reviews/decoding-speech-with-integrated-hybrid-signals-recorded-from-the-human/)

## intracranial-synthesis-decoder-architecture

- Table: [`intracranial-synthesis-decoder-architecture.csv`](intracranial-synthesis-decoder-architecture.csv) (7345 slot-filled, 180 pattern match, usual design in 79, 4 read in full)
- Inclusion rule: Studies that reconstruct speech acoustics from intracranial recordings made during overt, mouthed, attempted or imagined speech (the published intracranial-synthesis population pattern), classified by the neural-to-acoustic regression model their full text names: linear or regularized linear regression, recurrent network (LSTM/GRU), transformer, 3D convolution, DenseNet, unit selection. Boundary: a study counts under every design its full text names, including related-work mentions, so counts are upper bounds; heard-speech reconstruction and text-only decoders read out by TTS are outside the topic; versions of one study count once.
- Used in: [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../../reviews/generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/), [Neural Decoding of Overt Speech from ECoG Using Vision Transformers and Contrastive Representation Learning](../../reviews/neural-decoding-of-overt-speech-from-ecog-using-vision-transformers-and-contrastive-representation-l/), [Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks](../../reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks/), [Towards Closed-Loop Speech Synthesis From Stereotactic EEG: A Unit Selection Approach](../../reviews/towards-closed-loop-speech-synthesis-from-stereotactic-eeg-a-unit-selection-approach/)

## intracranial-synthesis-dilated-convolution-regressor

- Table: [`intracranial-synthesis-dilated-convolution-regressor.csv`](intracranial-synthesis-dilated-convolution-regressor.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Studies matched by the published intracranial speech-synthesis population pattern (acoustic reconstruction from ECoG, sEEG, depth or intracortical recordings during speech), classified by whether the neural-to-acoustic regressor is a stack of dilated (causal) convolutions, a temporal convolutional network or a WaveNet-style gated residual stack. Boundary: WaveNet used only as a vocoder on predicted spectrograms does not count; heard-speech reconstruction, text decoders, scalp EEG/MEG, video and reviews that the pattern admits are labelled outside the boundary; versions of one study count once.
- Used in: [Exploiting EEG-based Gamma-Band Time Frequency Feature in WaveNet Decoder Framework for High-Fidelity Speech Reconstruction](../../reviews/exploiting-eeg-based-gamma-band-time-frequency-feature-in-wavenet-decoder-framework-for-high-fidelit/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| A Study of Joint Effect on Denoising Techniques and Visual Cues to Improve Speech Intelligibility in Cochlear Implant Simulation |  |  |
| Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech inpainting: Context-based speech synthesis guided by video | 2023 |  |
| arxiv-2310.04644 |  |  |
| IMPROVING WHISPERED SPEECH RECOGNITION PERFORMANCE USING PSEUDO-WHISPERED BASED DATA AUGMENTATION | 2023 |  |
| Neural Speech Embeddings for Speech Synthesis Based on Deep Generative Networks |  |  |
| LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data |  |  |
| BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0 | 2023 |  |
| Towards Decoding Brain Activity During Passive Listening of Speech | 2024 |  |
| Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| ArEEG_Words: Dataset for Envisioned Speech Recognition using EEG for Arabic Words | 2024 |  |
| Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset | 2025 |  |
| UniCUE: Unified Recognition and Generation Framework for Chinese Cued Speech Video-to-Speech Generation |  |  |
| MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction |  |  |
| LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning | 2025 |  |
| emg2speech: synthesizing speech from electromyography using self-supervised speech models | 2026 |  |
| Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication | 2025 |  |
| arxiv-2512.04618 |  |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| Mechanistic Interpretability of Brain-to-Speech Models Across Speech Modes | 2026 |  |
| Mechanistic Interpretability of Brain-to-Speech Models Across Speech Modes | 2026 |  |
| Mechanistic Interpretability of Brain-to-Speech Models Across Speech Modes | 2026 |  |
| EMG-to-Speech with Fewer Channels |  |  |
| Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech |  |  |
| Investigating Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026 |  |
| Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 |  |
| Mechanistic Interpretability Reveals Shared Causal Subspaces in Brain-to-Speech Decoders |  |  |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 |  |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 |  |
| Mechanistic Interpretability Reveals Shared Causal Subspaces in Brain-to-Speech Decoders | 2026 |  |
| A silent speech system based on permanent magnet articulography and direct synthesis |  |  |
| doi-10.1016-j.heares.2018.11.009 |  |  |
| Exploring the acceptability of a lip-reading app in acute and critical care | 2026 |  |
| Key considerations in designing a speech brain-computer interface | 2017 |  |
| A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy | 2018 |  |
| Silent speech interfaces | 2010 |  |
| doi-10.1016-j.specom.2010.01.001 |  |  |
| doi-10.1038-s41586-019-1119-1 |  |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| doi-10.1038-s41586-025-09127-3 |  |  |
| A neural architecture for imagined and overt speech motor dynamics | 2026 |  |
| Dataset of Speech Production in intracranial Electroencephalography | 2022 |  |
| doi-10.1038-s41597-025-04741-2 |  |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates | 2019 |  |
| A neural speech decoding framework leveraging deep learning and speech synthesis | 2024 |  |
| Sensing technologies for silent speech interfaces | 2026 |  |
| Brain-to-speech decoding will require linguistic and pragmatic data | 2018 |  |
| doi-10.1088-1741-2552-ab0c59 |  |  |
| Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus | 2021 |  |
| Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models | 2023 |  |
| Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding | 2025 |  |
| Speaker Responsibility for Synthetic Speech Derived from Neural Activity | 2022 |  |
| Speech Production in Intracranial Electroencephalography: iBIDS Dataset | 2022 |  |
| A Neural Speech Decoding Framework Leveraging Deep Learning and Speech Synthesis |  |  |
| Speech Synthesis from Electrocorticogram During Imagined Speech Using a Transformer-Based Decoder and Pretrained Vocoder | 2024 |  |
| Natural speech re-synthesis from direct cortical recordings using a pre-trained encoder-decoder framework |  |  |
| Neural hierarchy for coding articulatory dynamics in speech imagery and production | 2025 |  |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks |  |  |
| Silent Speech Interfaces for Speech Restoration: A Review |  |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| SilentWhisper: Enabling User-Independent Ultra-Low Volume Whispered Speech Recognition | 2025 |  |
| Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach | 2021 |  |
| Towards naturalistic speech decoding from intracranial brain data | 2022 |  |
| Towards Closed-Loop Speech Synthesis From Stereotactic EEG: A Unit Selection Approach | 2022 |  |
| Generating Intelligible Audio Speech from Visual Speech | 2017 |  |
| Biosignal-based Spoken Communication: A Survey | 2017 |  |
| Degradation levels of continuous speech affect neural speech tracking and alpha power differently | 2022 |  |
| Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics | 2017 |  |
| The phase of cortical oscillations determines the perceptual fate of visual cues in naturalistic audiovisual speech | 2020 |  |
| Decoding and synthesizing tonal language speech from brain activity | 2023 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| doi-10.1145-3544548.3580706 |  |  |
| Artificial intelligence for brain-to-speech decoding in paralysis: a systematic review | 2026 |  |
| doi-10.1227-neu.0000000000003360_251 |  |  |
| doi-10.1371-journal.pbio.1001251 |  |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications | 2014 |  |
| Overt speech decoding from cortical activity: a comparison of different linear methods | 2023 |  |
| doi-10.3389-fnhum.2023.1334742 |  |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Machine-Learning Methods for Speech and Handwriting Detection Using Neural Signals: A Review | 2023 |  |
| Speech synthesis from intracranial stereotactic Electroencephalography using a neural vocoder | 2024 |  |
| The role of iconic gestures and mouth movements in face-to-face communication | 2021 |  |
| Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography | 2016 |  |
| Dissociable frequency regimes in human temporal cortex integrate facial and acoustic cues during natural speech | 2026 |  |
| High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework | 2026 |  |
| #neural2speech: Decoding Speech and Language from the Human Brain | 2024 |  |
| Direct Speech Synthesis from Non-audible Speech Biosignals: A Comparative Study | 2024 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| Synthetic faces as a lipreading support | 1998 |  |
| WhisperD: Dementia Speech Recognition and Filler Word Detection with Whisper |  |  |
| MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction | 2025 |  |
| MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction | 2025 |  |
| Hidden Markov models for visual speech synthesis with limited data | 2001 |  |
| SIVHA, visual speech synthesis system | 1998 |  |
| Robust articulatory speech synthesis using deep neural networks for BCI applications | 2014 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study |  |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model |  |  |
| Making a Thinking-Talking Head | 2007 |  |
| Speech recognition with speech synthesis models by marginalising over decision tree leaves |  |  |
| Effects of smiled speech on lips, larynx and acoustics | 2009 |  |
| HMM Based Continuous EOG Recognition for Eye-input Speech Interface | 2012 |  |
| Neural Responses to Speech-Specific Modulations Derived from a Spectro-Temporal Filter Bank |  |  |
| The role of glottal pulse rate and vocal tract length in the perception of speaker identity | 2009 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |
| Voice Source Waveform Analysis and Synthesis using Principal Component Analysis and Gaussian Mixture Modelling | 2009 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA |  |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface |  |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface |  |  |
| Inventory-Based Audio-Visual Speech Enhancement | 2012 |  |
| GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition | 2026 |  |
| LightL2S: Ultra-Low Complexity Lip-to-Speech Synthesis for Multi-Speaker Scenarios | 2025 |  |
| Towards Glottal Source Controllability in Expressive Speech Synthesis | 2012 |  |
| Objective and perceptual evaluation of parameterizations of 3D motion captured speech data | 2008 |  |
| Auditory and photo-realistic audiovisual speech synthesis for Dutch | 2011 |  |
| Multimodal translation | 2001 |  |
| One-Model Speech Recognition and Synthesis Based on Articulatory Movement HMMs | 2010 |  |
| Speech Synthesis based on Articulatory-Movement HMMs with Voice-source Codebooks | 2011 |  |
| Towards Sentence Level Imagined Speech Generation from EEG signals |  |  |
| Lipreadability of a Synthetic Talking Face in Normal Hearing and Hearing-Impaired Listeners | 2003 |  |
| Benefits of facial and textual information in understanding of vocoded speech | 2007 |  |
| isca-toth09_interspeech |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces | 2026 |  |
| Hush-Hush Speak: Speech Reconstruction Using Silent Videos |  |  |
| Photo-realistic visual speech synthesis based on AAM features and an articulatory DBN model with constrained asynchrony | 2011 |  |
| Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks | 2015 |  |
| Estimation of voice source and vocal tract parameters using combined subspace-based and amplitude spectrum-based algorithm | 1998 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| A neural architecture for imagined and overt speech motor dynamics | 2026 |  |
| CerebroVoice: Bilingual sEEG Speech Dataset | 2026 |  |
| Real-Time Lip Reading and Speech Synthesis Using CTC-CNN-BiLSTM Networks with Flask Deployment | 2024 |  |
| Decoding and synthesizing tonal language speech from brain activity | 2023 |  |
| Overt speech decoding from cortical activity: a comparison of different linear methods | 2023 |  |
| Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| A standardised test to evaluate audio-visual speech intelligibility in French | 2024 |  |
| Integrated visual transformer and flash attention for lip-to-speech generation GAN | 2024 |  |
| Subject-Agnostic Transformer-Based Neural Speech Decoding from Surface and Depth Electrode Signals | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech | 2024 |  |
| LUMINA: Linguistic unified multimodal Indonesian natural audio-visual dataset | 2024 |  |
| Using Automatic Speech Recognition to Measure the Intelligibility of Speech Synthesized from Brain Signals | 2023 |  |
| Implanted cortical neuroprosthetics for speech and movement restoration | 2024 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| An instantaneous voice-synthesis neuroprosthesis | 2025 |  |
| A Wearable AI-Driven Mask with Humidity-Sensing Respiratory Microphone for Non-Vocal Communication | 2025 |  |
| Wearable intelligent throat enables natural speech in stroke patients with dysarthria | 2026 |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy | 2026 |  |
| High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework | 2026 |  |
| A neural speech decoding framework leveraging deep learning and speech synthesis | 2024 |  |
| The evolution of speech communication devices for anarthria: a review | 2026 |  |
| Human auditory cortex preferentially tracks speech over music without explicit attention | 2026 |  |
| Encoding of speech modes and loudness in ventral precentral gyrus | 2026 |  |
| Prior exposure to speech rapidly modulates cortical processing of high-level linguistic structure | 2025 |  |
| Artificial intelligence for brain-to-speech decoding in paralysis: a systematic review | 2026 |  |
| Artificial intelligence for brain-to-speech decoding in paralysis: a systematic review | 2026 |  |
| Artificial intelligence for brain-to-speech decoding in paralysis: a systematic review | 2026 |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Reconstructing Speech from Human Auditory Cortex | 2012 |  |
| Reconstructing speech from human auditory cortex | 2012 |  |
| Brain-Machine Interfaces for Real-time Speech Synthesis | 2011 |  |
| Cognitive-motor brain-machine interfaces | 2013 |  |
| Perceptual restoration of masked speech in human cortex | 2016 |  |
| A Non-Invasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback | 2018 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks | 2019 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Speech synthesis from neural decoding of spoken sentences | 2019 |  |
| Two-stage visual speech recognition for intensive care patients | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Reconstruction of overt speech from Electrocorticographic (ECoG) data using deep neural networks | 2025 |  |

## intracranial-synthesis-intermediate-representation

- Table: [`intracranial-synthesis-intermediate-representation.csv`](intracranial-synthesis-intermediate-representation.csv) (7345 slot-filled, 180 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: The published intracranial-synthesis population (studies whose ledger text names an intracranial signal and speech synthesis or spectrogram reconstruction; 180 unique studies), classified by the intermediate representation between neural features and sound that its full text names: direct (mel/log/linear) spectrogram regression, articulatory kinematic intermediate, vocoder-parameter target (LPC, WORLD, LPCNet, cepstra), GAN latent, self-supervised or codec units, differentiable parametric synthesizer (DDSP-style). Boundary: mention counts (upper bounds); the pattern also admits reviews, perception and lip or EMG studies that cite intracranial work; versions once; formant-parameter decoders driving a rule-based synthesizer (Guenther 2009) count as interpretable acoustic parameters but not as differentiable synthesis. Counts in the review use the filtered decoder population (decoder_population_a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis); the unfiltered pattern counts are mention counts only.
- Used in: [A neural speech decoding framework leveraging deep learning and speech synthesis](../../reviews/a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/), [Decoding and synthesizing tonal language speech from brain activity](../../reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity/)

## intracranial-synthesis-neural-features

- Table: [`intracranial-synthesis-neural-features.csv`](intracranial-synthesis-neural-features.csv) (7345 slot-filled, 180 pattern match, usual design in 62, 3 read in full)
- Inclusion rule: Include studies that reconstruct speech acoustics (spectrograms, vocoder features or waveforms) from intracranial recordings (ECoG, sEEG or depth electrodes, intracortical arrays) made during overt, mouthed, attempted or imagined speech production. Boundary: exclude reconstruction of heard speech, text-only decoding read out by a TTS engine, and reviews or citation-only mentions; count versions of one study once. The ledger pattern also admits some reviews and text-decoding papers, so its count is an upper bound. Design of interest: the neural feature fed to the acoustic decoder (high-gamma envelope, wavelet multiband decomposition, low-frequency band power, phase-amplitude coupling).
- Used in: [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../../reviews/brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/), [MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction](../../reviews/mistr-multi-modal-ieeg-to-speech-synthesis-with-transformer-based-prosody-prediction-and-neural-phas/)

## intracranial-word-meaning-decoding-label

- Table: [`intracranial-word-meaning-decoding-label.csv`](intracranial-word-meaning-decoding-label.csv) (7345 slot-filled, 213 pattern match, usual design in 5, 9 read in full)
- Inclusion rule: Same population and window as the M04 topic. Design compared: the semantic label decoded: experimenter-defined categories (for example abstract vs concrete, animate vs inanimate), clusters derived from pretrained word embeddings, or regression onto the embedding itself.
- Used in: [Decoding semantics from natural speech using human intracranial EEG](../../reviews/decoding-semantics-from-natural-speech-using-human-intracranial-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Cross-Subject Semantic Decoding with Shared-Space Alignment for Generalized Neural Representation Learning | 2026 |  |
| Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study | 2026 |  |
| Semantic encoding during language comprehension at single-cell resolution | 2024 |  |
| Decoding semantic information from human electrocorticographic (ECoG) signals | 2011 |  |
| Decoding semantics from natural speech using human intracranial EEG | 2025 |  |
| Representational similarity learning reveals a graded multidimensional semantic space in the human brain | 2024 |  |
| All spectral frequencies of neural activity reveal semantic representation in the human anterior temporal lobe | 2026 |  |
| Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study | 2026 |  |
| Spatiotemporal Dynamics in Prespeech Semantic Category Decoding | 2025 |  |
| Evidence for a deep, distributed and dynamic code for animacy in human ventral anterior temporal cortex | 2021 |  |
| Shared computational principles for language processing in humans and deep language models | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract concepts | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |

## joint-end-to-end-lip-to-speech-training

- Table: [`joint-end-to-end-lip-to-speech-training.csv`](joint-end-to-end-lip-to-speech-training.csv) (7345 slot-filled, 165 pattern match, usual design in 15, 3 read in full)
- Inclusion rule: Video-to-speech studies (the 165-study population of the M06 video-to-speech-synthesis table), classified by whether the waveform generator is trained together with the visual-to-acoustic path (joint end-to-end waveform training) or is a pre-trained or separately trained vocoder, and whether a DDSP or harmonic-plus-noise signal model is used. Boundary: a study counts under every design its full text names (related-work mentions included, upper bound); end-to-end training that stops at mel or units with a separate vocoder is not joint waveform training; versions count once.
- Used in: [End-to-End Video-to-Speech Synthesis Using Generative Adversarial Networks](../../reviews/end-to-end-video-to-speech-synthesis-using-generative-adversarial-networks/), [NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing](../../reviews/naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita/), [SVTS: Scalable Video-to-Speech Synthesis](../../reviews/svts-scalable-video-to-speech-synthesis/)

## kumar-envisioned-speech-eeg-decoder

- Table: [`kumar-envisioned-speech-eeg-decoder.csv`](kumar-envisioned-speech-eeg-decoder.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders evaluated on the Kumar et al. (2018) envisioned-speech EEG recordings (Emotiv EPOC+, 14 channels, 128 Hz, 23 participants, 10 characters, 10 digits and 10 objects, one 10 s imagination period per class per participant), first public before 2025-10 (prior); 2025-10 to 2026-09 is [concurrent]. Versions of one study count once. Boundary: works that only cite the dataset, other Emotiv or Arabic envisioned-speech recordings, reviews, and subject-identification studies are excluded; decoders on these recordings that the target cites are included even without source text in the collection, with their design taken from the target's description. Design compared: decoder family and preprocessing (band filtering, ICA artifact removal) on 10-class and 30-class accuracy.
- Used in: [EEG imagined speech neuro-signal preprocessing and deep learning classification](../../reviews/eeg-imagined-speech-neuro-signal-preprocessing-and-deep-learning-classification/), [Speech decoding from EEG signals](../../reviews/speech-decoding-from-eeg-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Analysis of EEG frequency bands for Envisioned Speech Recognition | 2022 |  |
| A Transparent Baseline for Subject-Independent Imagined Speech EEG Decoding | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG |  |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| Speech Decoding from EEG Signals | 2025 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2025 |  |
| Envisioned speech recognition using EEG sensors (Kumar et al., Pers. Ubiquit. Comput. 2018) | 2018 |  |
| ThoughtViz (Tirupattur et al., ACM Multimedia 2018) | 2018 |  |
| Deep spatio-temporal model for EEG-based imagined speech recognition (Kumar and Scheme, ICASSP 2021) | 2021 |  |
| Thinking is like processing a sequence of spatial and temporal words (Gallo and Corchs, IJCNN 2024; NetTraST) | 2024 |  |
| Universal EEG encoder for learning diverse intelligent tasks (Jolly et al., BigMM 2019) | 2019 |  |

## kumar-envisioned-speech-eeg-features

- Table: [`kumar-envisioned-speech-eeg-features.csv`](kumar-envisioned-speech-eeg-features.csv) (7345 slot-filled, 4 pattern match, usual design in 2, 5 read in full)
- Inclusion rule: Same population as the M12 topic of this review; design compared: input representation and classifier, namely log band power per channel with a shallow classifier, statistical time-domain features with a shallow classifier, or band-filtered signal windows into a deep network. Boundary: band filtering used only for preprocessing before a deep network counts as band-filtered signals, not band power features; versions merged by title.
- Used in: [Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG](../../reviews/decoding-imagined-speech-a-strictly-subject-independent-approach-using-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Analysis of EEG frequency bands for Envisioned Speech Recognition | 2022 |  |
| A Transparent Baseline for Subject-Independent Imagined Speech EEG Decoding | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG |  |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| Speech Decoding from EEG Signals | 2025 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2025 |  |

## language-agnostic-intermediate-zero-shot-language-avsr

- Table: [`language-agnostic-intermediate-zero-shot-language-avsr.csv`](language-agnostic-intermediate-zero-shot-language-avsr.csv) (7345 slot-filled, 95 pattern match, usual design in 23, 6 read in full)
- Inclusion rule: Setting: VSR and AVSR decoders with text output that share or transfer a model across two or more languages (one model over several languages, a model pretrained or initialised in one language and used in another, or a design for user-chosen languages); separate models trained per benchmark in two languages (e.g., LRW and LRW-1000; SyncVSR, first public as arXiv:2406.12233, prior) are excluded because they test no cross-language step. Translation-only, speech-output and language-label-output systems (VSP-LLM, Whisper-Flamingo, AV2AV, Afouras 2020), reviews, perception and neural studies, datasets without a decoder, cued speech and non-lip sensors are excluded. Sources: the 95 unique studies matching the multilingual lip-reading search terms, the published multilingual lip-reading and output-language tables, and whole-collection term searches; versions merged by real title; one experiment reported twice counts once. Dated against 2025-03: prior before 2024-09 (24 included), [concurrent] 2024-09 to 2025-09 (5 included), [later] after 2025-09 (1 included); 142 excluded, 0 unclassified. Each prior is classified by what it needs from the language it recognizes: transcribed target-language speech in training, synthetic target-language video, a shared phonetic or unit intermediate, a romanized intermediate, or open-vocabulary recognition of a language with no speech in training. Boundary: zero-shot across datasets or modalities (AudioVSR, XLAVS-R) is not a held-out language. Audio-only zero-shot-language ASR (ASR2K and an allophone recognizer, target refs. [43]-[44]; MMS Zero-shot) is excluded because it has no visual input; MMS Zero-shot is the design origin. Single-language precedent: picture-to-pinyin-to-character lip reading for Mandarin (LipCH-Net).
- Used in: [Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations](../../reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r/)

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

## language-conditioned-neural-foundation-decoder

- Table: [`language-conditioned-neural-foundation-decoder.csv`](language-conditioned-neural-foundation-decoder.csv) (7345 slot-filled, 62 pattern match, usual design in 7, 3 read in full)
- Inclusion rule: Speech or language decoders from EEG, MEG or intracranial recordings that start from a checkpoint pretrained on large neural corpora (a neural foundation model), classified by how the class or text output is produced: a per-task head, a pretrained language model that generates text, or an instruction-conditioned query transformer that matches neural embeddings to text embeddings of class names. Boundary: speech-audio or video foundation models, reviews, surveys, data platforms and decoders trained from scratch are excluded; versions of one study count once; studies first public from 2026-02 on are concurrent or later and are not counted as prior.
- Used in: [EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding](../../reviews/eeg-prime-prototype-aligned-representation-learning-with-multi-level-conditioning-for-eeg-decoding/), [LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces](../../reviews/leaf-language-eeg-aligned-foundation-model-for-brain-computer-interfaces/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals | 2024 |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Pretraining Large Brain Language Model for Active BCI: Silent Speech |  |  |
| BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics | 2025 |  |
| Towards Unified Neural Decoding with Brain Functional Network Modeling |  |  |
| NeuroTTT: bridging the gap from pretraining to downstream tasks for EEG foundation models | 2025 |  |
| LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces |  |  |
| NeuroTTT: Bridging Pretraining-Downstream Task Misalignment in EEG Foundation Models via Test-Time Training |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding | 2026 |  |
| MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training |  |  |
| Hierarchic-EEG2Text: Assessing EEG-To-Text Decoding across Hierarchical Abstraction Levels | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Does EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Is EEG-to-Text Feasible in Real-World Scenarios? An In-Depth Analysis Using a Neuropsychology-Inspired Benchmark | 2026 |  |
| COFETT: Re-examining EEG-to-Text Feasibility with a Teacher-Forcing-Free Benchmark | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding |  |  |
| Cross-Subject Generalization in Decoding Perceived Speech from Non-Invasive Brain Recordings | 2026 |  |
| The 2026 PNPL Competition: Word Classification and Efficient Cross-Subject Generalisation in LibriBrain100 | 2026 |  |
| Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models | 2026 |  |
| MEG-GPT: A transformer-based foundation model for magnetoencephalography data | 2026 |  |
| Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding | 2026 |  |
| BaRISTA: Brain Scale Informed Spatiotemporal Representation of Human Intracranial Neural Activity | 2025 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |

## learned-tongue-lip-features-for-acoustic-mapping

- Table: [`learned-tongue-lip-features-for-acoustic-mapping.csv`](learned-tongue-lip-features-for-acoustic-mapping.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Studies that map ultrasound tongue images (with or without lip images) to acoustic features or a waveform with a trained model; prior = first public before 2016-03, [concurrent] 2016-03 to 2017-03 (target 2016-09). Population and include decisions follow the ultrasound-to-speech topic tables, plus works the target cites and works outside the collection known from reference lists. Design compared: the image representation fed to the acoustic mapping (tongue contour; PCA EigenTongues/EigenLips; autoencoder on one stream; a learned representation shared by the tongue and lip streams). Boundary: recognition-only systems, contour tracking, inverse mapping, corpora, reviews and theses excluded; versions counted once; works without source text are counted with the design their citing papers describe.
- Used in: [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../../reviews/an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Improving Neural Silent Speech Interface Models by Adversarial Training |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| doi-10.1587-transinf.2021edp7090 | 2021 |  |
| doi-10.1609-aaai.v35i16.17693 | 2021 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis | 2020 |  |
| isca-csapo20b_interspeech |  |  |
| isca-hueber08_interspeech |  |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces |  |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Towards a segmental vocoder driven by ultrasound and optical images of the tongue and lips | 2008 |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips | 2010 |  |
| Speech synthesis from real time ultrasound images of the tongue | 2004 |  |
| Prospects for a Silent Speech Interface using Ultrasound Imaging | 2006 |  |
| Mapping ultrasound-based articulatory images and vowel sounds with a deep neural network framework | 2016 |  |
| Creating Song From Lip and Tongue Videos With a Convolutional Vocoder | 2021 |  |
| Mapping between ultrasound and vowel speech using DNN framework | 2014 |  |

## lexical-tone-decoding

- Table: [`lexical-tone-decoding.csv`](lexical-tone-decoding.csv) (7345 slot-filled, 0 pattern match, usual design in 2, 7 read in full)
- Inclusion rule: Studies in the setting whose own decoder addresses lexical tone of a tonal language (Mandarin, Cantonese, Thai, Vietnamese and others): the tone term appears in title or abstract or at least three times outside the reference list, and the full text shows a decoder (classifier, recognizer or synthesizer) run on speech-production signals. Boundary: perception and neuroscience studies without a decoder, acoustic-only tone recognition, intonation or pitch-accent work, pure-tone or animal auditory studies, reviews and datasets are excluded; studies naming tone at most twice outside title and abstract are mentions and excluded, decoder-like titles screened in context; versions merged by title; target versions excluded. Design compared: how tone enters the decoder: a separate tone stream or model combined with segmental decoding; tone-only classification; tone folded into joint tonal units (toneme or tonal-syllable classes); tone left implicit in the output. A study counts under every design it uses.
- Used in: [A brain-to-text framework of decoding natural tonal sentences](../../reviews/a-brain-to-text-framework-of-decoding-natural-tonal-sentences/), [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../../reviews/acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/), [Decoding and synthesizing tonal language speech from brain activity](../../reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning | 2026 |  |
| LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning | 2025 |  |
| doi-10.1016-j.celrep.2024.114924 |  |  |
| Comparison of Classifiers for EMG based Speech Recognition | 2020 |  |
| Acoustic inspired brain-to-sentence decoder for logosyllabic language | 2024 |  |
| Investigation of contributions from cortical and subcortical brain structures for speech decoding |  |  |
| doi-10.1101-2024.03.16.585337 |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading | 2019 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| Acoustic Inspired Brain-to-Sentence Decoder for Logosyllabic Language | 2025 |  |
| Classify Imaginary Mandarin Tones with Cortical EEG Signals | 2020 |  |
| Classify Imaginary Mandarin Tones with Cortical EEG Signals |  |  |
| Neural control of lexical tone production in human laryngeal motor cortex | 2023 |  |
| Acoustic Inspired Brain-to-Sentence Decoder for Logosyllabic Language | 2025 |  |
| Acoustic Inspired Brain-to-Sentence Decoder for Logosyllabic Language | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |

## lightweight-lipreading-network

- Table: [`lightweight-lipreading-network.csv`](lightweight-lipreading-network.csv) (7345 slot-filled, 52 pattern match, usual design in 2, 6 read in full)
- Inclusion rule: Lip-reading decoders (video at test) whose full text names depthwise-separable convolution or a mobile image backbone (MobileNet, ShuffleNet, SqueezeNet, EfficientNet, GhostNet) as part of the recogniser, compared on the 156 prior and 22 [concurrent] studies of the shared population; separately, a depthwise-separable temporal (1D) convolution back end. Boundary: mentions in related work and references are not designs (snippets read for prior and concurrent hits); compression by quantisation or pruning only is out.
- Used in: [Designing Practical Models for Isolated Word Visual Speech Recognition](../../reviews/designing-practical-models-for-isolated-word-visual-speech-recognition/), [Lightweight Operations for Visual Speech Recognition](../../reviews/lightweight-operations-for-visual-speech-recognition/), [Towards Practical Lipreading with Distilled and Efficient Models](../../reviews/towards-practical-lipreading-with-distilled-and-efficient-models/)

## lip-image-input-reduction-pre-1995

- Table: [`lip-image-input-reduction-pre-1995.csv`](lip-image-input-reduction-pre-1995.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Visual and audio-visual speech decoders (lip or face video in, speech units, letters or words out) first public before 1995-03, from collection records whose title or component text names lip, lipreading, speechreading, visual or audio-visual speech, face or mouth, plus every decoder the target cites; merged by real title; perception, memory, clinical and production studies without a decoder excluded; target excluded. Dates against the target (1994-09): prior before 1994-03, [concurrent] 1994-03 to 1995-03, [later] after. Classified by the visual input the recognizer receives: raw or filtered lip pixels, transform magnitudes (FFT), hand-measured or thresholded lip geometry, markers, optical flow, or a learned linear projection of lip pixels (PCA, LDA). Boundary: projections of contour points, not pixels, are recorded separately; a design counts only when the study uses it, not when it mentions it.
- Used in: [See me, hear me: integrating automatic speech recognition and lip-reading](../../reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip-reading of Japanese Vowels Using Neural Networks | 1990 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| doi-10.1109-icassp.1993.319179 | 1993 |  |
| cited:goldschen-1993-thesis | 1993 |  |
| cited:mase-pentland-1991 | 1991 |  |
| cited:petajan-1984 | 1984 |  |
| cited:silsbee-bovik-1993 | 1993 |  |
| doi-10.1109-ijcnn.1992.226994 | 1992 |  |
| cited:yuhas-1989 | 1989 |  |
| doi-10.1109-icassp.1996.543250 | 1996 |  |
| doi-10.1109-icassp.1994.389567 | 1994 |  |

## lip-landmark-geometric-stream

- Table: [`lip-landmark-geometric-stream.csv`](lip-landmark-geometric-stream.csv) (7345 slot-filled, 1116 pattern match, usual design in 368, 5 read in full)
- Inclusion rule: Visual or audio-visual speech recognition studies (lip reading, VSR, AVSR; word or sentence level) whose ledger names lip reading, VSR, AVSR or an LRS/LRW benchmark. The design compared is whether facial or lip landmarks (coordinates, distances, contours, shape-model parameters) enter the recognizer as a feature stream next to or instead of pixels, and how that stream is encoded (graph convolution over landmarks versus other encoders). Boundary: landmarks used only to detect, align or crop the mouth do not count; a study counts under every design its full text names (upper bound, related-work mentions included); reviews count as pattern matches only; versions of one study count once.
- Used in: [Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource](../../reviews/landmark-guided-visual-feature-extractor-for-visual-speech-recognition-with-limited-resource/), [LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks](../../reviews/lipcoordnet-a-dual-stream-deep-learning-architecture-for-visual-speech-recognition-using-facial-landmarks/), [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../../reviews/lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/), [MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling](../../reviews/mvib-lip-multi-view-information-bottleneck-for-visual-speech-recognition-via-time-series-modeling/), [NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition](../../reviews/nestlipgnn-a-hierarchical-graph-neural-network-framework-with-nested-multi-granularity-learning-for/), [Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction](../../reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction/)

## lip-reading-recogniser-confusion-model-decoding

- Table: [`lip-reading-recogniser-confusion-model-decoding.csv`](lip-reading-recogniser-confusion-model-decoding.csv) (7345 slot-filled, 62 pattern match, usual design in 1, 4 read in full)
- Inclusion rule: Lip-reading decoders (video input, word or sentence output) in the one filtered population; a decoder has the design when its own experiment learns the recogniser's phoneme (or viseme) substitution, insertion and deletion pattern from held-out recogniser output and applies it at decoding to produce word hypotheses. Boundary: confusion matrices reported only as results, confusions used only to derive viseme classes, audio-visual fusion weights, and audio-only error models are excluded; audio-visual spoken term detection with learned confusion costs is recorded as a related design. One filtered lip-reading decoder population (the record names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; non-decoders removed by a checked list and a recognizer-term filter; versions merged by key and real title; target excluded), dated against 2016-04 (Image and Vision Computing, online April 2016): 134 prior with text (before 2015-10), 12 [concurrent] (2015-10 to 2016-10), 718 [later], 1 date unresolved. Lip-reading decoders the target cites that the collection lacks (21, among them Hazen 2006, Goldschen et al. 1994, Luettin and Thacker 1997, Yu 2008, Pei et al. 2013) are listed as prior decoders without text and get no design label; Hilder et al. 2010 is excluded (viseme clustering, no recogniser).
- Used in: [Visual Units and Confusion Modelling for Automatic Lip-reading](../../reviews/visual-units-and-confusion-modelling-for-automatic-lip-reading/)

## lipreading-front-end-spatial-reduction

- Table: [`lipreading-front-end-spatial-reduction.csv`](lipreading-front-end-spatial-reduction.csv) (7345 slot-filled, 418 pattern match, usual design in 7, 6 read in full)
- Inclusion rule: Lip-reading decoders of the shared population with a learned convolutional front end, classified by how the per-frame feature map is reduced before the temporal model, as their full text states it (snippets of every prior and [concurrent] hit read): pooling to a per-frame vector (global average pooling or a ResNet pooled output), a fully connected layer over the spatial map (including flatten then project), or spatial or spatiotemporal attention/pyramid modules in the front end. Boundary: hand-crafted features (DCT, PCA, AAM) and fully connected networks on raw pixels without a convolutional front end are excluded; related-work mentions are not designs; versions once.
- Used in: [Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading](../../reviews/spatio-temporal-fusion-based-convolutional-sequence-learning-for-lip-reading/)

## lipreading-joint-pixel-to-label-training

- Table: [`lipreading-joint-pixel-to-label-training.csv`](lipreading-joint-pixel-to-label-training.csv) (7345 slot-filled, 371 pattern match, usual design in 127, 5 read in full)
- Inclusion rule: Machine lip-reading recognizers (visual-only or audio-visual) that recognise words, phrases, letters, digits, phones or sentences from lip or face video and report a recognition result, merged by real title, plus every decoder the target cites and every earlier result listed in the OuluVS2, CUAVE, AVLetters and AVLetters2 comparison tables of Petridis et al. 2019; each labelled by how the visual front end and the classifier are trained: hand-crafted features with an HMM, SVM or template classifier; a deep network on hand-crafted features; learned features (autoencoder, bottleneck, CNN, Boltzmann machine) trained apart from a separate classifier; or joint training from mouth pixels to labels. Boundary: perception, synthesis, speaker identification, tracking, corpora without a recognizer and surveys are excluded; RBM pre-training followed by joint fine-tuning counts as joint training. Prior = first public before 2016-07, [concurrent] 2016-07 to 2017-07, [later] after (target first public 2017-01, arXiv:1701.05847v1); year-only 2016 records are date unresolved.
- Used in: [End-To-End Visual Speech Recognition With LSTMs](../../reviews/end-to-end-visual-speech-recognition-with-lstms/)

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
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| A Diffusion Network Approach to Visual Speech Recognition |  |  |
| doi-10.1007-978-3-319-54184-6_6 |  |  |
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
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss |  |  |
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
| CUAVE: a new audio-visual database for multimodal human-computer interface research (Patterson et al., ICASSP 2002) |  |  |
| Lip reading using a dynamic feature of lip images and convolutional neural networks |  |  |
| Audio-visual speech recognition using deep learning (Applied Intelligence) |  |  |
| Audio-visual deep learning for noise robust speech recognition |  |  |
| Extracting deep bottleneck features for visual speech recognition |  |  |
| Multimodal learning with deep Boltzmann machines (JMLR) |  |  |
| Multimodal fusion and learning with uncertain features applied to audiovisual speech recognition |  |  |
| Patch-based representation of visual speech |  |  |
| Learning dynamic stream weights for coupled-HMM-based audio-visual speech recognition |  |  |
| Towards a practical lipreading system |  |  |
| Audio-visual speech modeling for continuous speech recognition |  |  |
| Designing relevant features for visual speech recognition (ICASSP 2013) |  |  |
| MKPLS: Manifold kernel partial least squares for lipreading and speaker identification (CVPR 2013) |  |  |
| Lip-based visual speech recognition system (ICCST 2015) |  |  |
| Temporal multimodal learning in audiovisual speech recognition (CVPR 2016) |  |  |
| Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System |  |  |
| Multi-view automatic lip-reading using neural network (ACCV 2016 workshop) |  |  |
| Concatenated frame image based CNN for visual speech recognition (ACCV 2016 workshop) |  |  |
| Out of time: automated lip sync in the wild (ACCV 2016 workshop) |  |  |
| End-to-End Multi-View Lipreading |  |  |
| End-to-End Visual Speech Recognition for Small-Scale Datasets |  |  |

## lipreading-temporal-model-and-feature-learning

- Table: [`lipreading-temporal-model-and-feature-learning.csv`](lipreading-temporal-model-and-feature-learning.csv) (7345 slot-filled, 975 pattern match, usual design in 113, 6 read in full)
- Inclusion rule: Automatic lip-reading, visual speech recognition or audio-visual speech recognition studies whose ledger names optical-camera input, classified by the visual model their full text names: recurrent network (LSTM, GRU, RNN, Elman/Jordan or stochastic recurrent), time-delay neural network, learned deep features (CNN, DBN, autoencoder, DNN), hand-crafted appearance or shape features (DCT, PCA/eigenlips, AAM, HOG, LBP), HMM or SVM classifier. Boundary: studies whose full text names no automatic recognizer or classifier (human speechreading and perception studies) are excluded; a study counts under every design its text names, related-work mentions included (upper bound); versions count once; dated against the target's first public month 2016-01.
- Used in: [Audio-visual speech recognition using deep learning](../../reviews/audio-visual-speech-recognition-using-deep-learning/), [Comparing Phonemes and Visemes with DNN-based Lipreading](../../reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading/), [Deep Complementary Bottleneck Features for Visual Speech Recognition](../../reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition/), [Lipreading using Convolutional Neural Network](../../reviews/lipreading-using-convolutional-neural-network/), [Lipreading with Long Short-Term Memory](../../reviews/lipreading-with-long-short-term-memory/)

## listened-speech-noninvasive-text-decoder-pretrained-speech-model

- Table: [`listened-speech-noninvasive-text-decoder-pretrained-speech-model.csv`](listened-speech-noninvasive-text-decoder-pretrained-speech-model.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Text-generating decoders of listened speech from the two corpora the target uses (Brennan EEG, Gwilliams MEG-MASC), first public before 2025-11-29 for the prior count. Boundary: retrieval or classification of heard segments or words, acoustic-only output, other corpora (including reading corpora such as ZuCo), datasets without a decoder and reviews are excluded; versions of one study count once; works the target cites are screened by the same rule, including BrainECHO (arXiv v1). Design compared: how text is generated: a pretrained speech recogniser (Whisper encoder-decoder) fed with neural input or neural-predicted speech features, a pretrained text language model (GPT/BART/T5/LLM rescoring), or word-level retrieval or classification strung into text.
- Used in: [MindVoice: Reconstructing intelligible speech from non-invasive neural signals with pretrained priors](../../reviews/mindvoice-reconstructing-intelligible-speech-from-non-invasive-neural-signals-with-pretrained-priors/)

| Paper | Year | Evidence |
| --- | --- | --- |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors | 2026 |  |
| The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding |  |  |
| BrainECHO: Semantic Brain Signal Decoding through Vector-Quantized Spectrogram Reconstruction for Whisper-Enhanced Text Generation | 2024 |  |
| A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals | 2025 |  |

## listened-speech-noninvasive-text-decoding-route

- Table: [`listened-speech-noninvasive-text-decoding-route.csv`](listened-speech-noninvasive-text-decoding-route.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of listened (heard) speech from non-invasive recordings (scalp EEG or MEG) whose output is generated language (a word, character or phoneme sequence, including sentence text) or acoustic speech. Boundary: closed-set classification or retrieval of heard items, envelope-only reconstruction, auditory attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets without a decoder, reviews and neurophysiology studies are excluded; versions and further reports of one study are merged; works the target cites are screened by the same rule; candidates with an empty index year are dated from their first public version. Design compared: the route by which text is produced (framewise CTC, phoneme units, speech-model decoder, language-model generator, or language-model scoring of word evidence) among the studies with language output. prior = first public before 2025-12; [concurrent] 2025-12 to 2026-12 (target first public 2026-06, Research Square v1, 11 June 2026); [later] after 2026-12
- Used in: [Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG](../../reviews/non-invasive-brain-to-text-bcis-phoneme-level-sentence-reconstruction-from-meg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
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

## llm-avsr-modality-projector

- Table: [`llm-avsr-modality-projector.csv`](llm-avsr-modality-projector.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result (740 unique studies, 739 without the target), classified by how the main text maps encoder features into a language-model decoder: one linear or MLP layer, adapters, an attention-based connector, or routed expert projectors. Boundary: a study counts as a design only after the passage describing its mapping is read; related-work mentions, audio-only recognisers, recognisers with a Whisper or other non-language-model decoder, and synthesis work are excluded; versions count once; dated against 2025-05 (prior before 2024-11).
- Used in: [Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach](../../reviews/scaling-and-enhancing-llm-based-avsr-a-sparse-mixture-of-projectors-approach/)

## llm-avsr-token-rate-elasticity

- Table: [`llm-avsr-token-rate-elasticity.csv`](llm-avsr-token-rate-elasticity.csv) (7345 slot-filled, 740 pattern match, usual design in 2, 6 read in full)
- Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result (739 unique studies without the target), classified by how the full text sets the length of the speech-token or frame sequence given to the decoder: an LLM decoder named, a compression or downsampling rate applied to tokens or frames, one model serving several token or frame rates (Matryoshka, elastic inference, multi-rate or decimation-factor wording), LoRA, FLOPs and latency reporting. Boundary: a study counts under every design its text names (related-work mentions included, upper bounds); prior and [concurrent] matches count as designs only after their full-text passage is read; vision-language Matryoshka models are outside the population; the target cites them.
- Used in: [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../../reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/), [MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition](../../reviews/mome-mixture-of-matryoshka-experts-for-audio-visual-speech-recognition/), [Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models](../../reviews/omni-avsr-towards-unified-multimodal-speech-recognition-with-large-language-models/), [Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing](../../reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p/)

## lrw-audiovisual-word-recognition

- Table: [`lrw-audiovisual-word-recognition.csv`](lrw-audiovisual-word-recognition.csv) (7345 slot-filled, 44 pattern match, usual design in 29, 3 read in full)
- Inclusion rule: Studies whose ledger names both the English LRW benchmark (Lip Reading in the Wild, 500 words) and audio-visual recognition, classified by the audio input and the fusion design their full text names: raw waveform into a learned front end, or spectral features (MFCC, log-Mel, filterbank, spectrogram); concatenation followed by a recurrent fusion network, or attention/Transformer fusion; a pre-trained self-supervised or ASR front end. Boundary: LRW-1000 and other-language LRW variants are excluded; a study counts under every design its text names, related-work mentions included (upper bound); versions count once by key.
- Used in: [End-to-End Audiovisual Speech Recognition](../../reviews/end-to-end-audiovisual-speech-recognition/), [Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs](../../reviews/pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms/)

## luleaa-inner-speech-word-set-decoder-family

- Table: [`luleaa-inner-speech-word-set-decoder-family.csv`](luleaa-inner-speech-word-set-decoder-family.csv) (7345 slot-filled, 16 pattern match, usual design in 3, 5 read in full)
- Inclusion rule: Word-level decoders evaluated on the Lulea eight-word social/numerical inner-speech recordings (OpenNeuro ds004196, separately recorded EEG and fMRI; ds006033, simultaneous EEG-fMRI), any modality and class subset; versions merged; dataset descriptors without a decoding result, reviews and analyses without a decoder excluded. Design compared: EEG decoder family: hand-crafted features with a shallow classifier; convolutional network; network with an attention or transformer layer (fusion-only attention counts). prior = first public before 2025-04; [concurrent] 2025-04 to 2026-04 (target first public 2025-10, version of record); [later] after 2026-04.
- Used in: [Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data](../../reviews/deep-learning-for-inner-speech-recognition-a-pilot-comparative-study-of-eegnet-and-a-spectro-tempora/), [EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model](../../reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI | 2024 |  |
| Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models |  |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition | 2023 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2025 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI |  |  |
| Researching The Viability of Speech Imagery as a BCI Paradigm | 2026 |  |
| Deep learning for inner speech recognition: EEGNet vs spectro-temporal Transformer on bimodal EEG-fMRI | 2025 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model (v3; 2 approved with reservations) | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Bimodal electroencephalography-functional magnetic resonance imaging dataset | 2023 |  |
| Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition | 2023 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer | 2025 |  |

## mandarin-lipreading-phonetic-intermediate

- Table: [`mandarin-lipreading-phonetic-intermediate.csv`](mandarin-lipreading-phonetic-intermediate.csv) (7345 slot-filled, 62 pattern match, usual design in 1, 7 read in full)
- Inclusion rule: The Mandarin lip-reading decoder population (plan.population), classified from the full text (reference list removed) by the intermediate units named: pinyin or syllables, explicit tone prediction or tone labels, a multi-stage cascade, or none (direct characters or word classes). Boundary: counts are mentions (pattern match, upper bound; related-work discussion included); a study counts under every design its text names; versions once. Population: Mandarin lip-reading decoders: text-output lip-reading, VSR or AVSR systems that take lip or face video at test and report a result on a Mandarin corpus (LRW-1000, CMLR, CAS-VSR, CN-CVS, CNVSRC, MAVD, own corpora). Excluded: perception, neuroimaging and education studies, surveys, dataset or challenge description papers that report no decoder (dataset papers with baseline decoders such as LRW-1000 are included), enhancement, separation, synthesis and talking-face generation, cued speech, keyword spotting, non-visual modalities, non-Mandarin decoders. Versions merged by title (titles filled from manifests). Dated by first public version against 2019-08 (window 2019-02 to 2020-02 = concurrent).
- Used in: [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../../reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/), [VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance](../../reviews/vallr-pin-uncertainty-factorized-visual-speech-recognition-for-mandarin-with-pinyin-guidance/)

## mandarin-sentence-lipreading-cascade-free-phonetic-supervision

- Table: [`mandarin-sentence-lipreading-cascade-free-phonetic-supervision.csv`](mandarin-sentence-lipreading-cascade-free-phonetic-supervision.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Mandarin sentence-level lip-reading decoders: VSR or AVSR systems that take lip or face video at test and output Chinese character (or subword) sequences on a Mandarin sentence corpus (CMLR, CN-CVS, CNVSRC, MISP, Chinese-LiPS, own corpora), including challenge or dataset papers that report decoders, and the decoders the target cites in its CMLR comparison (no source text for five of them, counted as unclassified). Each study is labelled by its intermediate-unit design: pinyin or phonetic cascade (the character stage consumes the predicted intermediate); phonetic supervision of the visual encoder without a cascade (joint or pre-training); direct characters or subwords with no phonetic unit; frame-level alignment to audio units; speech as intermediate. Excluded: word-level classification (LRW-1000, CAS-VSR-W1k), keyword spotting, synthesis, enhancement, perception and neural studies, non-Mandarin decoders. Versions merged by title; dated by first public version against 2026-03.
- Used in: [Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment](../../reviews/cascade-free-mandarin-visual-speech-recognition-via-semantic-guided-cross-representation-alignment/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition | 2026 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization | 2025 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers |  |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder |  |  |
| The GUA-Speech System Description for CNVSRC Challenge 2023 |  |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition |  |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition |  |  |
| Multichannel AV-wav2vec2: A Framework for Learning Multichannel Multi-Modal Speech Representation |  |  |
| The NPU-ASLP-LiAuto System Description for Visual Speech Recognition in CNVSRC 2023 |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge |  |  |
| The NPU-ASLP System Description for Visual Speech Recognition in CNVSRC 2024 |  |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition |  |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge |  |  |
| Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing |  |  |
| Learning Speaker-Invariant Visual Features for Lipreading |  |  |
| AISHELL6-WHISPER: A Chinese Mandarin Audio-Visual Whisper Speech Dataset with Speech Recognition Baselines | 2025 |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines |  |  |
| AISHELL6-whisper: A Chinese Mandarin Audio-visual WHISPER SPEECH Dataset with Speech Recognition Baselines | 2025 |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance | 2025 |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance |  |  |
| MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading | 2026 |  |
| MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading |  |  |
| Multi-Dimensional Attention Networks for Robust Lipreading | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning |  |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment |  |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse |  |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines | 2026 |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines | 2026 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation | 2025 |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading | 2019 |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers | 2020 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge | 2025 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge | 2025 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |

## measured-tongue-data-to-3d-tongue-model

- Table: [`measured-tongue-data-to-3d-tongue-model.csv`](measured-tongue-data-to-3d-tongue-model.csv) (7345 slot-filled, 145 pattern match, usual design in 5, 4 read in full)
- Inclusion rule: Include systems that animate a 3D tongue shape (model, mesh or surface) frame by frame from direct measurements of the tongue during speech (ultrasound, EMA, optopalatography, tagged MRI), any signal. Boundary: exclude 3D tongues driven by acoustics, text, face motion or muscle commands, static 3D anatomy or static reconstructions of sustained sounds, 2D-only displays, face-only talking heads, perception (listener) studies of an animation, decoders and reviews; count versions once by title and one system once across papers. Rule tightened in triage (2026-12-01) to apply the population rules; the earlier wording included reconstructions and did not exclude perception studies.
- Used in: [Contour-based 3D tongue motion visualization using ultrasound image sequences](../../reviews/contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Progress in Animation of an EMA-Controlled Tongue Model for Acoustic-Visual Speech Synthesis |  |  |
| Speech animation using electromagnetic articulography as motion capture data |  |  |
| Contour-based 3D tongue motion visualization using ultrasound image sequences |  |  |
| A real-time framework for visual feedback of articulatory data using statistical shape models |  |  |
| Automatic animation of an articulatory tongue model from ultrasound images of the vocal tract | 2018 |  |
| Automatic animation of an articulatory tongue model from ultrasound images using Gaussian mixture regression | 2014 |  |
| A real-time framework for visual feedback of articulatory data using statistical shape models | 2016 |  |
| Opti-speech: a real-time, 3d visual feedback system for speech training | 2014 |  |
| From experiments to articulatory motion—A three dimensional talking head model | 2009 |  |
| From experiments to articulatory motion — A three dimensional talking head model | 2009 |  |
| Speech animation using EMA as motion capture data | 2013 |  |
| Optopalatograph: real-time feedback of tongue movement in 3D | 1998 |  |
| 3d tongue motion visualization based on ultrasound image sequences | 2014 |  |

## meg-speech-activity-detector-architecture

- Table: [`meg-speech-activity-detector-architecture.csv`](meg-speech-activity-detector-architecture.csv) (7345 slot-filled, 12 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Detectors of speech activity (speech versus silence or non-speech, per time point or per segment) from non-invasive MEG, during listening or speaking. Boundary: word, phoneme, sentence and semantic decoders, segment retrieval, yes/no decoding of trials already segmented by an acoustic detector, EEG-only and intracranial recordings, reviews and neurophysiology studies without a detector are excluded; versions of one study are merged by title; every work the target cites is screened by the same rule. One population for M05 and M06.
- Used in: [MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection](../../reviews/mebm-speech-multi-scale-enhanced-brainmagic-for-robust-meg-speech-detection/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning | 2024 |  |
| Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition | 2026 |  |

## multi-talker-av-recognition-fusion-of-all-faces

- Table: [`multi-talker-av-recognition-fusion-of-all-faces.csv`](multi-talker-av-recognition-fusion-of-all-faces.csv) (7403 slot-filled, 101 pattern match, usual design in 6, 4 read in full)
- Inclusion rule: Audio-visual speech recognizers whose test input contains two or more simultaneously transcribed talkers (overlapped or multi-talker speech) and whose output transcripts are tied to talkers, merged by real title, plus every decoder the target cites. Boundary: single-target systems that treat interfering speech as noise, multi-person video with one talker at a time, separation or extraction without transcription, active speaker detection or diarization without transcription, synthesis, datasets, perception studies and audio-only systems are excluded.
- Used in: [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../../reviews/audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/), [End-to-end audio-visual speech recognition for overlapping speech](../../reviews/end-to-end-audio-visual-speech-recognition-for-overlapping-speech/), [Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video](../../reviews/unified-audio-visual-modeling-for-recognizing-which-face-spoke-when-and-what-in-multi-talker-overlap/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Audio-visual Multi-channel Recognition of Overlapped Speech |  |  |
| Audio-visual multi-channel speech separation, dereverberation and recognition |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party |  |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset |  |  |
| Cocktail-Party Audio-Visual Speech Recognition |  |  |
| End-to-end audio-visual speech recognition for overlapping speech |  |  |
| End-to-end multi-talker audio-visual ASR using an active speaker attention module |  |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| Joint Speaker Features Learning for Audio-visual Multichannel Speech Separation and Recognition |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition |  |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge |  |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge |  |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |

## nam-whisper-converter-time-mapping

- Table: [`nam-whisper-converter-time-mapping.csv`](nam-whisper-converter-time-mapping.csv) (7345 slot-filled, 60 pattern match, usual design in 18, 5 read in full)
- Inclusion rule: Systems converting non-audible murmur or whispered speech into audible speech audio (same candidate pattern as the published whisper-conversion tables, plus a main-text keyword search for sequence-to-sequence or autoregressive terms near murmur or whisper over the whole collection), each classified by how the input and output time axes are paired: frame-synchronous mapping on time-aligned or duration-matched pairs (DTW, stretching, simultaneous recording); length-preserving mapping without aligned pairs (unpaired, self-supervised units, rules); non-autoregressive decoding with durations onto a time-aligned simulated target; or autoregressive decoding with no input-output time correspondence. Boundary: electrolaryngeal input, recognition-only systems, enhancement without conversion, speech-to-speech translation from voiced speech, corpora without a converter, reviews excluded; versions merged by real title; dated at 2025-08.
- Used in: [NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models](../../reviews/nam-to-speech-conversion-with-multitask-enhanced-autoregressive-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Acoustic Compensation Method for Accepting Different Recording Devices in Body-Conducted Voice Conversion | 2010 |  |
| Whispered-to-voiced Alaryngeal Speech Conversion with Generative Adversarial Networks |  |  |
| End-to-End Whisper to Natural Speech Conversion using Modified Transformer Network |  |  |
| Attention-Guided Generative Adversarial Network for Whisper to Normal Speech Conversion (AGAN-W2SC) |  |  |
| Generative Models for Improved Naturalness, Intelligibility, and Voicing of Whispered Speech |  |  |
| WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions |  |  |
| Vocoder-Free Non-Parallel Conversion of Whispered Speech With Masked Cycle-Consistent Generative Adversarial Networks |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| MaskCycleGAN-based Whisper to Normal Speech Conversion | 2024 |  |
| Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset | 2025 |  |
| WhisperVC: Decoupled Cross-Domain Alignment and Speech Generation for Low-Resource Whisper-to-Normal Conversion |  |  |
| FlowW2N: Whispered-to-Normal Speech Conversion via Flow-Matching | 2026 |  |
| WhispEar: A Bi-directional Framework for Scaling Whispered Speech Conversion via Pseudo-Parallel Whisper Generation | 2026 |  |
| Improvement to a NAM-captured whisper-to-speech system | 2009 |  |
| doi-10.1088-1742-6596-1237.2.022106 |  |  |
| Voice conversion for various types of body transmitted speech | 2009 |  |
| Voice conversion for enhancing various types of body-conducted speech detected with non-audible murmur microphone | 2010 |  |
| doi-10.1145-3544548.3580706 |  |  |
| Conversion of body conducted unvoiced speech (murmur) to normal speech using hidden Markov model (HMM) | 2018 |  |
| Integrating Gray Wolf Optimization with Deep Learning for Enhancing NAM-to-Speech Conversion | 2024 |  |
| Non-audible murmur enhancement based on statistical conversion using air- and body-conductive microphones in noisy environments | 2015 |  |
| Predicting F0 and voicing from NAM-captured whispered speech | 2008 |  |
| VocalHUM: real-time whisper-to-speech enhancement for patients with vocal frailty | 2023 |  |
| Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion | 2022 |  |
| Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion |  |  |
| Improvement Speaker Similarity for Zero-Shot Any-to-Any Voice Conversion of Whispered and Regular Speech |  |  |
| Reconstruction of continuous voiced speech from whispers |  |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs | 2018 |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs |  |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement based on Real-Time Statistical Voice Conversion |  |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion | 2018 |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones in Noisy Environments |  |  |
| Improvement to a NAM captured whisper-to-speech system | 2008 |  |
| Improving Intelligibility of Enhanced Non-Audible Murmur Speech in Noisy Environments | 2015 |  |
| Improving intelligibility of Nonaudible Murmur Enhancement in Noisy Environments / 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |
| リアルタイム統計的声質変換のDSP上への実装 (Real-time statistical voice conversion implementation on DSP) | 2013 |  |
| Silent Communication: whispered speech-to-clear speech conversion | 2010 |  |
| Acoustic compensation method for accepting different recording devices in body-conducted voice conversion | 2010 |  |
| isca-toda05_interspeech |  |  |
| isca-nakagiri06_interspeech |  |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones | 2015 |  |
| 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |

## neural-encoder-decoder-text-decoding

- Table: [`neural-encoder-decoder-text-decoding.csv`](neural-encoder-decoder-text-decoding.csv) (7345 slot-filled, 145 pattern match, usual design in 63, 4 read in full)
- Inclusion rule: Same population as neural-text-output-unit: neural decoders (ECoG, intracortical, sEEG, EEG, MEG) that output text and report a word, character or phoneme error rate. The design compared is the sequence decoder: an autoregressive encoder-decoder (sequence-to-sequence, attention or Transformer decoder), a CTC-trained network, or HMM/Viterbi decoding. Boundary: a paper is counted under every decoder its full text names (upper bounds, including mentions of other work); reviews count as pattern matches only; versions count once.
- Used in: [Machine translation of cortical activity to text with an encoder-decoder framework](../../reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework/)

## neural-sentence-level-decoding

- Table: [`neural-sentence-level-decoding.csv`](neural-sentence-level-decoding.csv) (7345 slot-filled, 929 pattern match, usual design in 2, 5 read in full)
- Inclusion rule: Brain-signal studies (ECoG, sEEG, intracortical, scalp EEG, MEG, fNIRS) whose ledger text names a sentence, phrase or utterance and decoding, classification or recognition. Included: a decoder whose output is a multi-word utterance (closed-set sentence or phrase identity, or a word or phone sequence decoded from continuous utterances), whether the speech was heard, read or produced. Excluded: isolated-unit decoders (phonemes, vowels, syllables, single words), acoustic reconstruction, attention or partner decoding, studies without a decoder, reviews, non-brain signals. Versions and further reports of one experiment merged. prior = first public before 2017-07; [concurrent] 2017-07 to 2018-07 (target accepted manuscript online 2018-01); later after 2018-07.
- Used in: [Real-time classification of auditory sentences using evoked cortical activity in humans](../../reviews/real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.3389-fnins.2015.00217 |  |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |

## neural-signal-state-space-model-decoder

- Table: [`neural-signal-state-space-model-decoder.csv`](neural-signal-state-space-model-decoder.csv) (7345 slot-filled, 90 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: Speech or language decoders from EEG, MEG, ECoG, sEEG or intracortical recordings whose decoder applies deep state-space layers (S4, S5, Mamba or another structured or selective state-space sequence layer) to the neural signal. Boundary: classical state-space models (Kalman filters, linear dynamical systems, probabilistic latent-state models), state-space layers applied only to audio, attention-detection studies, studies that only cite or list such a model, and participant or electrode labels such as S4 or S5 are excluded; versions of one study count once.
- Used in: [MEGState: Phoneme Decoding from Magnetoencephalography Signals](../../reviews/megstate-phoneme-decoding-from-magnetoencephalography-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| Generalizable, real-time neural decoding with hybrid state-space models | 2025 |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| MEGState: Phoneme Decoding from Magnetoencephalography Signals |  |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Does EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text |  |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding | 2026 |  |
| Reconstructing the brain’s language network from non-invasive EEG enables interpretable speech decoding | 2026 |  |
| HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction | 2026 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |

## neural-speech-event-detection

- Table: [`neural-speech-event-detection.csv`](neural-speech-event-detection.csv) (7345 slot-filled, 22 pattern match, usual design in 15, 6 read in full)
- Inclusion rule: Detectors that decide speech present versus absent over time (frame- or segment-level speech/non-speech states, speech onsets or offsets) from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical; fNIRS checked), in any speech mode (overt, attempted, mouthed, perceived, imagined). One population serves M06, M03 and M11. Boundary: acoustic voice activity detection on the audio, output-side VAD metrics, trial-level speech-versus-rest classification without event timing (recorded separately), reviews, perception or neuroscience analyses without a detector, and papers that only cite a detector are excluded; versions and multiple reports of one experiment merged by title; studies known only from reference lists counted as prior without source text; first-public dates from the earliest version.
- Used in: [Decoding speech intent from non-frontal cortical areas](../../reviews/decoding-speech-intent-from-non-frontal-cortical-areas/), [Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects](../../reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and/), [The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings](../../reviews/the-nested-hierarchy-of-overt-mouthed-and-imagined-speech-activity-evident-in-intracranial-recording/)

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

## neural-speech-synthesis-decoder

- Table: [`neural-speech-synthesis-decoder.csv`](neural-speech-synthesis-decoder.csv) (7345 slot-filled, 179 pattern match, usual design in 12, 4 read in full)
- Inclusion rule: Acoustic speech reconstruction or synthesis from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) during speech production in any mode (overt, attempted, mimed, whispered, imagined). Design compared: the mapping to acoustics (regression to acoustic features, unit selection or pattern matching, adversarial generator). Boundary: perception-only reconstruction, reviews, text-only decoders, limb-motor-imagery synthesizer control and classify-then-play systems are excluded; versions of one study count once; prior = first public before 2022-07.
- Used in: [Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models](../../reviews/direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning/), [Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach](../../reviews/speech-synthesis-from-stereotactic-eeg-using-an-electrode-shaft-dependent-multi-input-convolutional/), [Synthesizing intelligible utterances from EEG of imagined speech](../../reviews/synthesizing-intelligible-utterances-from-eeg-of-imagined-speech/), [Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework](../../reviews/synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework/), [Towards Voice Reconstruction from EEG during Imagined Speech](../../reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework | 2022 |  |
| doi-10.1038-s41586-019-1119-1 |  |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus | 2021 |  |
| Speech Production in Intracranial Electroencephalography: iBIDS Dataset | 2022 |  |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks |  |  |
| Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach | 2021 |  |
| Towards Closed-Loop Speech Synthesis From Stereotactic EEG: A Unit Selection Approach | 2022 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |

## non-acoustic-recognizer-feature-selection-and-reduction

- Table: [`non-acoustic-recognizer-feature-selection-and-reduction.csv`](non-acoustic-recognizer-feature-selection-and-reduction.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Recognizers or classifiers of words, digits, phones or sentences from non-acoustic speech signals measured on the speaker (surface EMG, ultrasound tongue imaging with or without lip video, ultrasonic Doppler, EMA or permanent-magnet articulography, palatography, depth video) that report a recognition score; the design compared is how the high-dimensional sensor features are reduced before the classifier: projection (PCA, LDA, eigen-images, MLLT), relevance-based selection of original features or sensors, or no reduction step. Dated against the target first public 2014-09: prior before 2014-03, [concurrent] 2014-03 to 2015-03. Boundary: systems that decode with the acoustic signal at test, speech synthesis or mapping without a recognizer, phonetic studies, perception studies, reviews and device papers are excluded; lip-video-only and audio-visual recognizers are excluded from the count and enter only as deciding priors for the video stream, except depth-video recognizers that report video-only or depth-only results (Galatas 2012); versions merged by title; six decoders the target cites are counted with the design the target attributes to them (Secs. 1, 2.1, 3.1).
- Used in: [Enhancing Multimodal Silent Speech Interfaces with Feature Selection](../../reviews/enhancing-multimodal-silent-speech-interfaces-with-feature-selection/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface |  |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Session Independent Non-Audible Speech Recognition Using Surface Electromyography |  |  |
| Articulatory Feature Classification Using Surface Electromyography |  |  |
| Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture |  |  |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography |  |  |
| A Spectral Mapping Method for EMG-based Recognition of Silent Speech |  |  |
| Session-Independent EMG-Based Speech Recognition |  |  |
| Towards a Silent Speech Interface for Portuguese: Surface Electromyography and the nasality challenge |  |  |
| Array-based Electromyographic Silent Speech Interface |  |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect |  |  |
| Hidden Markov Model Classification of Myoelectric Signals in Speech |  |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface |  |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface |  |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing |  |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers |  |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface |  |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface |  |  |
| Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition |  |  |
| Towards Continuous Speech Recognition Using Surface Electromyography |  |  |
| Speech Recognition Using EMG; Mime Speech Recognition |  |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face |  |  |
| The MUTE Silent Speech Recognition System |  |  |
| Multi resolution discriminative models for subvocalic speech recognition |  |  |
| Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition |  |  |
| Automatic Speech Recognition Experiments with Articulatory Data |  |  |
| Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography |  |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition |  |  |
| Impact of Different Speaking Modes on EMG-based Speech Recognition |  |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces |  |  |
| Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging |  |  |
| Modeling coarticulation in large vocabulary EMG-based speech recognition (Schultz and Wand, Speech Communication 2010) |  |  |
| Ultrasonic sensing for robust speech recognition (Srinivasan, Raj and Ezzat, ICASSP 2010) |  |  |
| Multimodal Silent Speech Interface based on Video, Depth, Surface Electromyography and Ultrasonic Doppler: Data Collection and First Recognition Results (Freitas, Teixeira and Dias, SPASR 2013) |  |  |
| Automatic Speech Recognition based on Ultrasonic Doppler Sensing for European Portuguese (Freitas, Teixeira, Vaz and Dias, IberSPEECH 2012) |  |  |
| Classification of voiceless speech using facial muscle activity and vision based techniques (Yau, Arjunan and Kumar, TENCON 2008) |  |  |
| Development of a (silent) speech recognition system for patients following laryngectomy (Fagan et al., Med. Eng. Phys. 2008) |  |  |

## non-acoustic-speech-activity-detection

- Table: [`non-acoustic-speech-activity-detection.csv`](non-acoustic-speech-activity-detection.csv) (7345 slot-filled, 119 pattern match, usual design in 74, 4 read in full)
- Inclusion rule: Include studies that detect speech versus non-speech (or voiced/unvoiced, mouth open/closed as a VAD proxy, speech onset/endpoint) from a non-acoustic signal: lip/face video, ultrasound tongue imaging, ultrasonic Doppler, radar, EMG, EMA, EEG/MEG/ECoG. Boundary: audio-visual systems count when a visual-only or non-acoustic branch is evaluated; papers that only apply an acoustic VAD to their audio match the pattern and inflate the upper bound.
- Used in: [Real-time audio-visual voice activity detection for speech recognition in noisy environments](../../reviews/real-time-audio-visual-voice-activity-detection-for-speech-recognition-in-noisy-environments/), [Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks](../../reviews/voice-activity-detection-for-ultrasound-based-silent-speech-interfaces-using-convolutional-neural-networks/)

## noninvasive-decoding-segmentation

- Table: [`noninvasive-decoding-segmentation.csv`](noninvasive-decoding-segmentation.csv) (7345 slot-filled, 1458 pattern match, usual design in 310, 2 read in full)
- Inclusion rule: Language or text decoding studies whose ledger names scalp EEG or MEG. The design compared is how the decoder is segmented at test time: windows locked to known events supplied to the decoder (word, stimulus or keystroke onsets) versus continuous decoding that infers segmentation itself (CTC, asynchronous or sliding-window decoding). Boundary: event-locked training with continuous test-time decoding counts as continuous; reviews count as pattern matches only.
- Used in: [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../../reviews/brain-to-text-decoding-a-non-invasive-approach-via-typing/), [Continuous Silent Speech Recognition using EEG](../../reviews/continuous-silent-speech-recognition-using-eeg/)

## noninvasive-language-decoder-search

- Table: [`noninvasive-language-decoder-search.csv`](noninvasive-language-decoder-search.csv) (7345 slot-filled, 335 pattern match, usual design in 251, 5 read in full)
- Inclusion rule: Language, text or semantic decoding studies whose ledger names a non-invasive recording (fMRI/BOLD, fNIRS, MEG or scalp EEG): decoding words, sentences, stories or meaning from perceived, read, imagined or produced language. Boundary: encoding-only or activation-mapping studies and reviews are matched by the ledger pattern but are not deciding priors; versions of one study count once. The design compared is the decoding search: forward encoding-model scoring of candidate word sequences, direct classification, contrastive retrieval of candidates, or sequence-to-sequence generation.
- Used in: [Semantic reconstruction of continuous language from non-invasive brain recordings](../../reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings/)

## noninvasive-perceived-word-decoder-architecture

- Table: [`noninvasive-perceived-word-decoder-architecture.csv`](noninvasive-perceived-word-decoder-architecture.csv) (7345 slot-filled, 503 pattern match, usual design in 11, 7 read in full)
- Inclusion rule: Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening to or reading words, sentences or stories), any decoder type. Boundary: a study that also decodes imagined or spoken items counts when it decodes a perception condition; excluded are production-only tasks (imagined, covert, mimed, spoken, typed), reviews, datasets without a decoder, neurophysiology or clinical studies without a language decoder, acoustic or envelope reconstruction, attention decoding, sub-word units only (phonemes, vowels, letters), selection spellers and other signals (fMRI, fNIRS, intracranial). Versions and further reports of one study are merged. Novelty checks use a whole-wiki full-text scan across all signals. prior = first public before 2024-06; [concurrent] 2024-06 to 2025-06 (target first public 2024-12, arXiv:2412.17829); [later] after 2025-06.
- Used in: [Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation](../../reviews/decoding-eeg-speech-perception-with-transformers-and-vae-based-data-augmentation/), [HDND: Hierarchical Dynamic Neural Decoding for Multilingual Word/Character Retrieval from Non-Invasive Brain Recordings](../../reviews/hdnd-hierarchical-dynamic-neural-decoding-for-multilingual-word-character-retrieval-from-non-invasive-brain-recordings/), [Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text](../../reviews/removing-timing-shortcuts-improves-non-invasive-brain-to-text/), [Technical Report on RUNE: Beyond Alignment in MEG-to-Text Decoding](../../reviews/technical-report-meg2text-beyond-alignment-in-non-invasive-brain-to-text/), [Towards decoding individual words from non-invasive brain recordings](../../reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings/)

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

## noninvasive-perception-decoder-spatial-front-end

- Table: [`noninvasive-perception-decoder-spatial-front-end.csv`](noninvasive-perception-decoder-spatial-front-end.csv) (7345 slot-filled, 503 pattern match, usual design in 33, 5 read in full)
- Inclusion rule: Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening or reading), any decoder type; the population and exclusions of the perception-decoder topic table are re-dated to this target. Boundary: production-only tasks, reviews, datasets without a decoder, neurophysiology without a language decoder, acoustic or envelope reconstruction, sub-word units only, spellers, intracranial recordings and other signals are excluded; versions merged. Design compared: how the spatial front end is built and whether the decoder's learned spatial and temporal weights are converted into cortical source maps and spectra. prior = first public before 2026-02; [concurrent] 2026-02 to 2027-02 (target first public 2026-08, arXiv:2608.01481); year-only 2026 dates resolved from publisher records (all decoders among them first public 2026-03 or later) or excluded on topic.
- Used in: [Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval](../../reviews/interpretable-meg-decoding-of-perceived-speech-cortical-sources-and-the-stimulus-features-that-d/)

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
| Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters | 2025 |  |
| A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals | 2025 |  |
| DELTA: Language Diffusion-based EEG-to-Text Architecture | 2025 |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |

## noninvasive-sentence-decoder-test-segmentation

- Table: [`noninvasive-sentence-decoder-test-segmentation.csv`](noninvasive-sentence-decoder-test-segmentation.csv) (7345 slot-filled, 111 pattern match, usual design in 18, 3 read in full)
- Inclusion rule: Sentence or word-sequence text decoders from scalp EEG or MEG, first public before 2026-02, any task (perception, reading, speaking, imagined speech, typing). Boundary: closed-set word or character classifiers, speech or waveform synthesis scored only through an ASR, intracranial recordings, reviews, datasets without a decoder and non-neural signals are excluded; versions of one study count once; works dated within 2026 without a month are date unresolved and not counted as prior. Design compared: test-time segmentation, i.e. whether the decoder is given unit onsets (word fixations, word positions, keystrokes) or decodes a whole trial or window without them (CTC, sequence-to-sequence over the window, sliding windows).
- Used in: [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../../reviews/accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Improving EEG based Continuous Speech Recognition | 2019 |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| Improving EEG based continuous speech recognition using GAN | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems | 2020 |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Brain-to-Text Decoding: A Non-invasive Approach via Typing |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| DELTA: Language Diffusion-based EEG-to-Text Architecture | 2025 |  |
| Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding | 2026 |  |
| Towards Sentence Level Imagined Speech Generation from EEG signals |  |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |

## noninvasive-speech-decoding-objective

- Table: [`noninvasive-speech-decoding-objective.csv`](noninvasive-speech-decoding-objective.csv) (7345 slot-filled, 538 pattern match, usual design in 98, 6 read in full)
- Inclusion rule: Speech or language decoding studies from scalp EEG or MEG (perceived, imagined, attempted or overt). The design compared is the training objective of the decoder: contrastive alignment to a speech or text embedding with ranking of candidates, regression of an acoustic or feature target, or classification into fixed classes. Boundary: EEG/MEG used only as an auxiliary channel to another sensor still counts; reviews are excluded; versions count once.
- Used in: [Decoding speech perception from non-invasive brain recordings](../../reviews/decoding-speech-perception-from-non-invasive-brain-recordings/), [EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG](../../reviews/eeg-to-voice-decoding-of-spoken-and-imagined-speech-using-non-invasive-eeg/)

## noninvasive-speech-decoding-source-space-features

- Table: [`noninvasive-speech-decoding-source-space-features.csv`](noninvasive-speech-decoding-source-space-features.csv) (7345 slot-filled, 655 pattern match, usual design in 8, 6 read in full)
- Inclusion rule: Decoders that classify or reconstruct speech units (imagined, covert, overt or perceived speech) from scalp EEG or MEG, whose ledger names the signal, a speech unit and decoding or classification. Design compared: features computed in an anatomical source space (inverse solution on a head model: cortical currents, minimum-norm, sLORETA, beamformer, VBMEG) versus sensor-space features (channels, or statistical components such as ICA or SOBI without a head model). Boundary: ECoG and intracortical recordings are outside this topic because they need no inverse model; encoding-only analyses, ERP studies without a classifier, reviews, toolboxes and surveys are excluded; a source term used only in related work does not count; versions count once. target first public 2016-05 (Frontiers in Neuroscience, online 2016-05-03); prior before 2015-11; [concurrent] 2015-11 to 2016-11; [later] after 2016-11.
- Used in: [Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents](../../reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents/), [Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI](../../reviews/spatiotemporal-encoding-signatures-of-covert-speech-revealed-by-source-localized-eeg-and-fmri/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Kernel convolution model for decoding sounds from time-varying neural responses | 2015 |  |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| doi-10.5220-0003769603700373 | 2012 |  |
| Temporal dynamics of the speech readiness potential, and its use in a neural decoder of speech-related movements | 2015 |  |
| Temporal dynamics of the speech readiness potential, and its use in a neural decoder of speech-motor intention | 2015 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding Speech Perception by Native and Non-Native Speakers Using | 2013 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |

## online-speech-decoder-architecture

- Table: [`online-speech-decoder-architecture.csv`](online-speech-decoder-architecture.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Population: primary reports of an implanted BCI (intracortical, ECoG, endovascular or sEEG) used online by people with paralysis or severe speech impairment for communication or computer control (speech decoding or synthesis, spelling, handwriting, typing, cursor or click). Excluded: offline-only decoding, neuroscience analyses, hardware, motor or effector control, non-human subjects, reviews, participants without paralysis (epilepsy monitoring); versions and multiple reports of one experiment merged. Studies known only by citation are kept as prior without text and not classified. Design compared (M06): the network family of the online speech decoder (speech decoding or synthesis studies of the population only): recurrent (GRU, LSTM, RNN), Transformer, other or unclassified. Boundary: offline benchmark decoders are outside the population; a study counts under the family that runs online.
- Used in: [Long-term independent use of an intracortical brain–computer interface for speech and cursor control](../../reviews/long-term-independent-use-of-an-intracortical-brain-computer-interface-for-speech-and-cursor-control/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication |  |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| doi-10.1038-s41586-025-09127-3 |  |  |
| doi-10.1038-s41591-026-04414-6 |  |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| An accurate and rapidly calibrating speech neuroprosthesis | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Representation of verbal thought in motor cortex and implications for speech neuroprostheses | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2024 |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| doi-10.1109-tbme.2021.3069119 |  |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Restoring brain-to-text communication in a person with dysarthria from pontine stroke using an intracortical brain-computer interface | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| A brain-computer typing interface using finger movements | 2023 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A click-based electrocorticographic brain-computer interface enables | 2023 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| A flexible intracortical brain-computer interface for typing using finger movements | 2024 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A | 2024 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Longevity of a Brain-Computer Interface for Amyotrophic Lateral Sclerosis | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2024 |  |
| A click-based electrocorticographic brain-computer interface enables l | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| An instantaneous voice-synthesis neuroprosthesis | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2025 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after p | 2025 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Feedback control policies employed by people using intracortical brain-computer interfaces. | 2017 |  |
| High performance communication by people with paralysis using an intra | 2015 |  |
| Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS. | 2016 |  |
| Signal-independent noise in intracortical brain-computer interfaces causes movement time properties inconsistent with Fitts law. | 2017 |  |
| Retrospectively supervised click decoder calibration for self-calibrating point-and-click brain-computer interfaces. | 2016 |  |
| Rapid calibration of an intracortical brain-computer interface for people with tetraplegia. | 2018 |  |
| Remapping cortical modulation for electrocorticographic brain-computer interfaces: a somatotopy-based approach in individuals with upper-limb paralysis. | 2018 |  |
| A Comparison of Intention Estimation Methods for Decoder Calibration in Intracortical Brain-Computer Interfaces. | 2018 |  |
| Brain-machine interface cursor position only weakly affects monkey and human motor cortical activity in the absence of arm movements. | 2018 |  |
| Cortical control of a tablet computer by people with paralysis | 2018 |  |
| Principled BCI Decoder Design and Parameter Selection Using a Feedback Control Model. | 2019 |  |
| Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience | 2021 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| Home Use of a Percutaneous Wireless Intracortical Brain-Computer Interface by Individuals With Tetraplegia | 2021 |  |
| The Discriminative Kalman Filter for Bayesian Filtering with Nonlinear and Nongaussian Observation Models | 2020 |  |
| Speech-related dorsal motor cortex activity does not interfere with iB | 2021 |  |
| Speech-related dorsal motor cortex activity does not interfere with iBCI cursor control | 2021 |  |
| Generalizable cursor click decoding using grasp-related neural transients | 2021 |  |
| Effects of Peripheral Haptic Feedback on Intracortical Brain-Computer Interface Control and Associated Sensory Responses in Motor Cortex | 2021 |  |
| Spelling interface using intracortical signals in a completely locked-in patient enabled via auditory neurofeedback training | 2022 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Long-term unsupervised recalibration of cursor BCIs | 2023 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication | 2023 |  |

## perceived-speech-meg-unit-classifier-architecture

- Table: [`perceived-speech-meg-unit-classifier-architecture.csv`](perceived-speech-meg-unit-classifier-architecture.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Classifiers of perceived speech units (phonemes, phone pairs, phonetic features, syllables) or of speech activity (speech versus silence) from non-invasive MEG recorded while people listen to speech. Boundary: word-level, sentence and semantic decoders, segment retrieval, sound-category decoding, production, imagery and covert tasks, EEG-only and intracranial recordings, datasets with word-level baselines only, reviews and neurophysiology studies without a classifier are excluded; versions of one study are merged by title; every work the target cites is screened by the same rule. One population for M03 and M06.
- Used in: [MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification](../../reviews/megconformer-conformer-based-meg-decoder-for-robust-speech-and-phoneme-classification/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding Phone Pairs from MEG Signals Across Speech Modalities | 2025 |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| MEGState: Phoneme Decoding from Magnetoencephalography Signals |  |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification | 2026 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks |  |  |
| Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG | 2026 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning | 2024 |  |
| Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition | 2026 |  |
| Neural dynamics of phoneme sequences reveal position-invariant code for content and order | 2022 |  |
| Introducing MEG-MASC a high-quality magneto-encephalography dataset |  |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |

## perceived-speech-meg-unit-classifier-backbone

- Table: [`perceived-speech-meg-unit-classifier-backbone.csv`](perceived-speech-meg-unit-classifier-backbone.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Classifiers of perceived speech units (phonemes, phone pairs, phonetic features, syllables) or of speech activity (speech versus silence) from non-invasive MEG recorded while people listen to speech. Boundary: word-level, sentence and semantic decoders, segment retrieval, sound-category decoding, production, imagery and covert tasks, EEG-only and intracranial recordings, datasets with word-level baselines only, reviews and neurophysiology studies without a classifier are excluded; versions of one study are merged by title; every work the target cites is screened by the same rule. One population for M03 and M06.
- Used in: [MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification](../../reviews/mebm-phoneme-multi-scale-enhanced-brainmagic-for-end-to-end-meg-phoneme-classification/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding Phone Pairs from MEG Signals Across Speech Modalities | 2025 |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| MEGState: Phoneme Decoding from Magnetoencephalography Signals |  |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification | 2026 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks |  |  |
| Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG | 2026 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning | 2024 |  |
| Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition | 2026 |  |
| Neural dynamics of phoneme sequences reveal position-invariant code for content and order | 2022 |  |
| Introducing MEG-MASC a high-quality magneto-encephalography dataset |  |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |

## perception-imagery-cross-condition-model

- Table: [`perception-imagery-cross-condition-model.csv`](perception-imagery-cross-condition-model.csv) (7345 slot-filled, 112 pattern match, usual design in 8, 5 read in full)
- Inclusion rule: Neural decoding or encoding studies (EEG, MEG, ECoG, sEEG, intracortical, fMRI, fNIRS) that use responses recorded during perception (listening, or overt production) to model, decode or transform responses recorded during imagery or covert speech of the same material: training on one condition and testing on the other, joint training on both, or mapping imagined responses into perceived-response space. Boundary: studies that only compare imagery and perception descriptively (activation maps, connectivity) with no cross-condition model are excluded; reviews and datasets without a model are excluded; versions of one study count once.
- Used in: [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../../reviews/a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/), [Zero-Shot Imagined Speech Decoding via Imagined-to-Listened MEG Mapping](../../reviews/zero-shot-imagined-speech-decoding-via-imagined-to-listened-meg-mapping/)

## phoneme-rnn-ctc-lm-decoding

- Table: [`phoneme-rnn-ctc-lm-decoding.csv`](phoneme-rnn-ctc-lm-decoding.csv) (7345 slot-filled, 97 pattern match, usual design in 61, 5 read in full)
- Inclusion rule: Neural or articulatory speech decoders that emit phoneme (or character) probabilities with a recurrent or CTC-trained network and convert them to words with an n-gram or neural language model. Included: sEMG, EEG, ECoG and intracortical; online or offline. Excluded: closed-set word classifiers and direct audio synthesis.
- Used in: [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/), [A high-performance neuroprosthesis for speech decoding and avatar control](../../reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/), [A high-performance speech neuroprosthesis](../../reviews/a-high-performance-speech-neuroprosthesis/), [Brain2Char: a deep architecture for decoding text from brain recordings](../../reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/), [High-performance brain-to-text communication via handwriting](../../reviews/high-performance-brain-to-text-communication-via-handwriting/), [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../../reviews/iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/)

## pretrained-emg-encoder-for-speech-synthesis

- Table: [`pretrained-emg-encoder-for-speech-synthesis.csv`](pretrained-emg-encoder-for-speech-synthesis.csv) (7345 slot-filled, 33 pattern match, usual design in 14, 6 read in full)
- Inclusion rule: Surface-EMG studies that synthesize speech (waveform, acoustic features, speech units or articulatory features for a synthesizer) from EMG, plus EMG representation models evaluated on such a task; versions merged by title. Boundary: EMG-to-text recognition only, speech-to-EMG generation, non-EMG signals, physiology and perception studies, and reviews are excluded; the codec-design prior BioCodec is excluded because it has no EMG speech task. Design compared: how the EMG encoder is initialised before the speech task (trained from scratch on the target corpus; pretrained on the same corpus; pretrained across speakers or other articulatory modalities; self-supervised on EMG).
- Used in: [MyoCodec: A Streaming Neural Codec for Electromyography](../../reviews/myocodec-a-streaming-neural-codec-for-electromyography/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Digital Voicing of Silent Speech |  |  |
| An Improved Model for Voicing Silent Speech |  |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion |  |  |
| Towards EMG-to-Speech with a Necklace Form Factor | 2024 |  |
| Deep Speech Synthesis from Multimodal Articulatory Representations | 2024 |  |
| Articulatory Feature Prediction from Surface EMG during Speech Production | 2025 |  |
| Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling | 2025 |  |
| From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach |  |  |
| emg2speech: synthesizing speech from electromyography using self-supervised speech models | 2026 |  |
| TinyMyo: a tiny foundation model for flexible EMG signal processing at the edge | 2025 |  |
| Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only | 2025 |  |
| EMG-to-Speech with Fewer Channels |  |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading |  |  |
| EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals | 2017 |  |
| Digital Voicing of Silent Speech |  |  |
| An Improved Model for Voicing Silent Speech |  |  |
| Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control | 2026 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| Towards EMG-to-Speech with a Necklace Form Factor | 2024 |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| Codebook Clustering for Unit Selection based EMG-to-Speech Conversion |  |  |
| Investigating Objective Intelligibility in Real-Time EMG-to-Speech Conversion |  |  |
| CSL-EMG Array: An Open Access Corpus for EMG-to-Speech Conversion |  |  |
| TAP-ETS: Time Aligned Phoneme Guiding for EMG-to-Speech Synthesis | 2026 |  |
| Articulatory Feature Prediction from Surface EMG during Speech Production |  |  |
| GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition | 2026 |  |
| Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment | 2026 |  |
| DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets |  |  |
| isca-toth09_interspeech |  |  |
| Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces | 2026 |  |
| Towards EMG-to-Speech with a Necklace Form Factor |  |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |

## pretrained-language-model-brain-text-decoder

- Table: [`pretrained-language-model-brain-text-decoder.csv`](pretrained-language-model-brain-text-decoder.csv) (7345 slot-filled, 688 pattern match, usual design in 16, 8 read in full)
- Inclusion rule: Brain-signal studies (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical) whose ledger text names language or text decoding. Included: a decoder whose output is multi-word language (closed-set sentence, phrase or passage identity, or a phone, character, word or token sequence), whether the language was read, heard, produced, attempted or imagined. Excluded: isolated-unit decoders (phonemes, vowels, characters, single words or commands), acoustic reconstruction, selection-based spelling (P300, SSVEP, cursor), attention or perception studies without a language decoder, reviews, datasets, non-brain signals. Versions and further reports of one study merged. Design compared: the decoding search (closed-set classification, phone models with Viterbi search, CTC, attention encoder-decoder trained from scratch, a pretrained language model steered or fine-tuned on brain features). prior = first public before 2021-06; [concurrent] 2021-06 to 2022-06 (target first public 2021-12, arXiv); [later] after 2022-06.
- Used in: [DELTA: Language Diffusion-based EEG-to-Text Architecture](../../reviews/delta-language-diffusion-based-eeg-to-text-architecture/), [EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG](../../reviews/eeg2text-cn-an-exploratory-study-of-open-vocabulary-chinese-text-eeg-alignment-via-large-language-mo/), [On Creating A Brain-To-Text Decoder](../../reviews/on-creating-a-brain-to-text-decoder/), [Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification](../../reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Improving EEG based Continuous Speech Recognition | 2019 |  |
| On Neural Phone Recognition of Mixed-Source ECoG Signals | 2019 |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| Improving EEG based continuous speech recognition using GAN | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems | 2020 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| doi-10.1038-s41593-020-0608-8 |  |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Real-time classification of auditory sentences using evoked cortical activity in humans | 2018 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation |  |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Improving EEG based Continuous Speech Recognition | 2019 |  |
| On Neural Phone Recognition of Mixed-Source ECoG Signals | 2019 |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| Improving EEG based continuous speech recognition using GAN | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems | 2020 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| doi-10.1038-s41593-020-0608-8 |  |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Real-time classification of auditory sentences using evoked cortical activity in humans | 2018 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation |  |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |
| Speech Recognition via fNIRS Based Brain Signals | 2018 |  |

## pretrained-speech-model-in-brain-to-text-benchmark-decoder

- Table: [`pretrained-speech-model-in-brain-to-text-benchmark-decoder.csv`](pretrained-speech-model-in-brain-to-text-benchmark-decoder.csv) (7345 slot-filled, 19 pattern match, usual design in 7, 7 read in full)
- Inclusion rule: Sentence text decoders from intracortical attempted-speech recordings of participants T12 (Willett 2023, Brain-to-Text '24) or T15 (Card 2024, Brain-to-Text '25), any decoder design, online or offline. Excluded: voice synthesis or cursor control from the same recordings, handwriting BCIs, inner-speech-only decoders, reviews, and studies matched only by full text that do not use these recordings. Versions of one study count once. Design compared: whether the decoder reuses a model pretrained on speech audio (an ASR encoder, or an ASR encoder-decoder that generates text), a pretrained text language model as decoder, or only networks trained from scratch on neural data with an external n-gram or WFST language model. Novelty check: full-text pattern for Whisper, wav2vec 2.0 or HuBERT used with neural signals, any signal.
- Used in: [BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding](../../reviews/brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| arxiv-2501.09459 |  |  |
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
| A generalizable speech neuroprosthesis | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs |  |  |
| Cross-subject decoding of human neural data for speech Brain Computer Interfaces |  |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces |  |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis |  |  |
| Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding |  |  |
| A generalizable speech neuroprosthesis |  |  |
| zhang2026masbit |  |  |

## pretrained-speech-recognizer-decoding-visual-features

- Table: [`pretrained-speech-recognizer-decoding-visual-features.csv`](pretrained-speech-recognizer-decoding-visual-features.csv) (7345 slot-filled, 740 pattern match, usual design in 429, 6 read in full)
- Inclusion rule: Visual and audio-visual speech recognizers with text output (the 740-study lip-reading and AVSR population, versions merged by record key, target excluded), classified by whether the weights of a pretrained audio speech recognizer decode video-derived features (lip reading) or features fused into that recognizer (audio-visual recognition), the recognizer kept frozen or fine-tuned. Boundary: an ASR used only as teacher, pseudo-labeller, scorer or separate audio branch is excluded; a pretrained text LLM decoder is counted apart; known prior designs outside the population are added (u-HuBERT, AVFormer).
- Used in: [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../../reviews/cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/), [LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading](../../reviews/lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading/)

## pretrained-tts-adaptation-for-video-to-speech

- Table: [`pretrained-tts-adaptation-for-video-to-speech.csv`](pretrained-tts-adaptation-for-video-to-speech.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Studies that synthesize a speech waveform from lip or face video together with text (a given script or text predicted by a lip reader), from components/M06/text-and-video-to-speech-decoder plus systems that the read priors cite; labelled per study for whether the speech generator is pre-trained elsewhere and kept frozen or adapted, whether durations come from lip-text alignment, and whether the text comes from a lip reader. Boundary: video-only synthesizers, talking-head generation, recognition and lip-to-text plus TTS cascades run without video timing are excluded; versions once. A keyword scan over the 205-candidate video-to-speech population (main text) checks for pre-trained or frozen speech generators.
- Used in: [LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech](../../reviews/lipadapter-text-to-video-alignment-is-all-you-need-for-lip-to-speech/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading |  |  |
| Towards Accurate Lip-to-Speech Synthesis in-the-Wild | 2023 |  |
| VSpeechLM: A Visual Speech Language Model for Visual Text-to-Speech Task | 2025 |  |
| FunCineForge: A Unified Dataset Toolkit and Model for Zero-Shot Movie Dubbing in Diverse Cinematic Scenes | 2026 |  |
| DiFlowDubber: Discrete Flow Matching for Automated Video Dubbing via Cross-Modal Alignment and Synchronization | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |

## radar-ssr-input-representation

- Table: [`radar-ssr-input-representation.csv`](radar-ssr-input-representation.csv) (7345 slot-filled, 32 pattern match, usual design in 21, 5 read in full)
- Inclusion rule: Speech or silent-speech recognition studies that classify speech units from radar or RF reflections or transmissions of the articulators (IR-UWB, FMCW, SFCW, CW Doppler, mmWave, Wi-Fi or RFID backscatter); the design compared is the representation fed to the classifier: hand-engineered features (distances, envelopes, velocity or spectral descriptors) versus raw frames or spectrograms fed to a learned network. Boundary: radar used only to recover the acoustic vibration of the throat or vocal folds is excluded; datasets without a recognizer are excluded; versions of one study count once; ledger hits from non-radar papers are inside the pattern-match upper bound.
- Used in: [IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases](../../reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases/), [Movement Detection of Tongue and Related Body Parts Using IR-UWB Radar](../../reviews/movement-detection-of-tongue-and-related-body-parts-using-ir-uwb-radar/)

## radar-word-recognition-features-and-classifier

- Table: [`radar-word-recognition-features-and-classifier.csv`](radar-word-recognition-features-and-classifier.csv) (7345 slot-filled, 35 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: Recognition (classification or decoding) of speech items from radar or other RF sensing of the face or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi channel sensing, RFID or backscatter), first public at any date, versions merged by title. Excluded: acoustic sonar and ultrasonic sensing, throat microphones, neural telemetry, articulator characterization or movement detection without speech items, voiced-speech audio recovery without recognition, datasets without a recognizer, reviews, and works the target cites that use other signals. Chronology from the first-public month: prior before 2021-02, concurrent 2021-02 to 2022-02, later after.
- Used in: [RaSSpeR: Radar-based Silent Speech Recognition](../../reviews/rassper-radar-based-silent-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases |  |  |
| arxiv-2509.26409 |  |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar |  |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| doi-10.1109-access.2023.3344177 | 2023 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar |  |  |
| A user-friendly headset for radar-based silent speech recognition | 2022 |  |
| A User-Friendly Headset for Radar-Based Silent Speech Recognition |  |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interface | 2025 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces |  |  |
| Evaluation of different antenna types and positions in a stepped frequency continuous-wave radar for silent speech recognition | 2022 |  |
| Evaluation of Different Antenna Types and Positions in a Stepped Frequency Continuous-Wave Radar-Based Silent Speech Interface |  |  |
| Microwave Speech Recognizer Empowered by a Programmable Metasurface | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| A large-scale Wi-Fi channel state information dataset for contactless human speech recognition | 2026 |  |
| Towards contactless silent speech recognition based on detection of active and visible articulators using IR-UWB radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar | 2022 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar | 2022 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar |  |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask |  |  |
| Ultrawideband Speech Sensing | 2009 |  |
| Non-Invasive Silent Phoneme Recognition Using Microwave Signals | 2018 |  |
| We Can Hear You with Wi-Fi! | 2016 |  |

## reasoning-trace-before-transcript

- Table: [`reasoning-trace-before-transcript.csv`](reasoning-trace-before-transcript.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Within the population of the topic non-lip visual context speech recognition: recognisers that, inside one model, generate an intermediate text (a description of the visual context, a phonetic sequence or a reasoning trace) before the transcript and are trained to do so. Boundary: external two-stage pipelines (OCR, retrieved object words or a separate vision-language model producing text that is then given to the recogniser as a prompt or bias list) are counted separately as the closest design; chain-of-thought prompting of a frozen model and post-decoding rewriting are not the design.
- Used in: [Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning](../../reviews/seeing-the-context-rich-visual-context-aware-speech-recognition-via-multimodal-reasoning/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning |  |  |

## recognizer-text-guidance-emg-to-speech

- Table: [`recognizer-text-guidance-emg-to-speech.csv`](recognizer-text-guidance-emg-to-speech.csv) (7345 slot-filled, 54 pattern match, usual design in 29, 9 read in full)
- Inclusion rule: Surface-EMG speech synthesis systems (EMG to audible speech), first public before 2026-03 (target first public 2026-09; concurrent window 2026-03 to 2027-03), classified by whether text predicted from the EMG is used at inference: none, a recognition-then-synthesis cascade, or recognizer text guiding an EMG-conditioned generator. Boundary: recognition-only, speech-to-EMG, EMG as an auxiliary channel to audio, non-EMG signals and reviews excluded; text used only as a training loss or as an evaluation reference does not count; versions of one study count once; EMG systems the target cites are added when absent from the collection.
- Used in: [GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition](../../reviews/gets-guiding-emg-to-speech-synthesis-via-silent-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Digital Voicing of Silent Speech |  |  |
| An Improved Model for Voicing Silent Speech |  |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion |  |  |
| Deep Speech Synthesis from Multimodal Articulatory Representations | 2024 |  |
| Articulatory Feature Prediction from Surface EMG during Speech Production | 2025 |  |
| Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling | 2025 |  |
| emg2speech: synthesizing speech from electromyography using self-supervised speech models | 2026 |  |
| Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only | 2025 |  |
| EMG-to-Speech with Fewer Channels |  |  |
| EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals | 2017 |  |
| Digital Voicing of Silent Speech |  |  |
| An Improved Model for Voicing Silent Speech |  |  |
| Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control | 2026 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| Towards EMG-to-Speech with a Necklace Form Factor | 2024 |  |
| Codebook Clustering for Unit Selection based EMG-to-Speech Conversion |  |  |
| Investigating Objective Intelligibility in Real-Time EMG-to-Speech Conversion |  |  |
| Articulatory Feature Prediction from Surface EMG during Speech Production |  |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography |  |  |
| DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets |  |  |
| Synthesizing Speech from Electromyography using Voice Transformation Techniques |  |  |
| Towards EMG-to-Speech with a Necklace Form Factor |  |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |
| Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach | 2014 |  |
| CSL-EMG Array: An Open Access Corpus for EMG-to-Speech Conversion | 2020 |  |
| Silent Speech Interface With Vocal Speaker Assistance Based on Convolution-Augmented Transformer | 2023 |  |
| Cross-Speaker Training and Adaptation for Electromyography-to-Speech Conversion | 2024 |  |
| Phoneme Classification for Speech Synthesiser Using Differential EMG Signals between Muscles | 2005 |  |
| An Optimized EMG Encoder to Minimize Soft Speech Loss for Speech to EMG Conversions | 2024 |  |
| Multiaccent EMG-to-Speech Optimized Transduction With PerFL and MAML Adaptations | 2024 |  |
| Uncertainty-aware few-shot learning for silent speech decoding | 2025 |  |
| Speech Synthesis from Surface Electromyogram Signal | 2005 |  |
| Frame-Based SEMG-to-Speech Conversion | 2006 |  |
| A Speech Synthesizer Using Facial EMG Signals | 2008 |  |
| Prediction of Acoustic Feature Parameters Using Myoelectric Signals | 2010 |  |
| Further Investigations on EMG-to-speech Conversion | 2012 |  |

## recurrent-network-non-acoustic-speech-recognizer

- Table: [`recurrent-network-non-acoustic-speech-recognizer.csv`](recurrent-network-non-acoustic-speech-recognizer.csv) (7345 slot-filled, 437 pattern match, usual design in 9, 3 read in full)
- Inclusion rule: Decoders that output text or classes (phones, words, phrases, sentences) from non-acoustic speech signals measured on the speaker (flesh-point magnetic sensing, EMG, ultrasound, lip video, neural recordings) with an LSTM or GRU recurrent network as the recognizer, classified by direction (unidirectional or bidirectional) and signal. Boundary: audio-visual systems count only with a reported video-only recognizer; synthesis or conversion without text output, acoustic-to-articulatory inversion, emotion and voice-activity detection, and papers that only mention LSTMs are excluded; versions of one study count once.
- Used in: [Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network](../../reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm/)

## self-recorded-word-lipreading-attention

- Table: [`self-recorded-word-lipreading-attention.csv`](self-recorded-word-lipreading-attention.csv) (6960 slot-filled, 407 pattern match, usual design in 6, 3 read in full)
- Inclusion rule: Deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors (not public benchmarks such as LRW, GRID, OuluVS, AVLetters, CUAVE or MIRACL-VC1), first public 2016-01 to 2024-10; each labelled from its method section: attention module in the network / none. Boundary: sentence or character transcription, letters and isolated single sounds, few-shot enrolment on encoders pretrained on public corpora, non-camera sensors, dataset papers without a classifier of their own, and studies first public from 2024-10 on are excluded; versions merged.
- Used in: [Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures](../../reviews/lip-reading-with-deep-learning-a-comprehensive-analysis-of-model-architectures/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network | 2024 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Visual Speech Recognition using VGG16 Convolutional Neural Network | 2021 |  |
| Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network | 2023 |  |
| Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory | 2019 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Architecture | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Lip reading using deep learning in Turkish language | 2024 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Neural network-based method for visual recognition of driver's voice commands using attention mechanism | 2023 |  |
| Lip reading using deep learning in Turkish language | 2024 |  |

## self-recorded-word-lipreading-cnn-recurrent

- Table: [`self-recorded-word-lipreading-cnn-recurrent.csv`](self-recorded-word-lipreading-cnn-recurrent.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors (not public benchmarks such as LRW, GRID, OuluVS, AVLetters, CUAVE or MIRACL-VC1), first public 2016-01 to 2024-06 (prior to the target, first public 2025-01 in print; [concurrent] 2024-07 to 2025-07); each labelled from its method section: convolutional front-end followed by a recurrent back-end (LSTM, BiLSTM, GRU or BiGRU) / other design. Population and include decisions are those of the topic table self-recorded-word-lipreading-attention, with Pourmousa and Özen 2024 (online 2024-09) moved to [concurrent]; two earlier studies without source text in the collection that a read paper describes are added and labelled from that description. Boundary: sentence or character transcription, letters and isolated single sounds, few-shot enrolment on encoders pretrained on public corpora, non-camera sensors, dataset papers without a classifier of their own are excluded; versions merged; every work the target cites gets a decision.
- Used in: [Analysis of Lip Reading of Assamese Digits using Deep Learning](../../reviews/analysis-of-lip-reading-of-assamese-digits-using-deep-learning/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network | 2024 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Visual Speech Recognition using VGG16 Convolutional Neural Network | 2021 |  |
| Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network | 2023 |  |
| Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory | 2019 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Architecture | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Lip reading using deep learning in Turkish language | 2024 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Neural network-based method for visual recognition of driver's voice commands using attention mechanism | 2023 |  |

## sentence-level-neural-voice-synthesis-decoder

- Table: [`sentence-level-neural-voice-synthesis-decoder.csv`](sentence-level-neural-voice-synthesis-decoder.csv) (7345 slot-filled, 136 pattern match, usual design in 3, 5 read in full)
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

## sentence-lipreading-encoder-architecture

- Table: [`sentence-lipreading-encoder-architecture.csv`](sentence-lipreading-encoder-architecture.csv) (7345 slot-filled, 633 pattern match, usual design in 233, 6 read in full)
- Inclusion rule: Studies that decode sentence-level or open-vocabulary speech from lip or face video, alone or with audio (the 633-study population of M06/sentence-lipreading-sequence-objective), classified by the temporal encoder their full text names: Conformer, Transformer encoder, recurrent (LSTM/GRU), or temporal convolution (TCN/TDNN). Boundary: a study counts under every encoder its text names, including related-work mentions (upper bound); audio-only ASR is out of scope; versions count once by key.
- Used in: [Audio-Visual Efficient Conformer for Robust Speech Recognition](../../reviews/audio-visual-efficient-conformer-for-robust-speech-recognition/), [E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience](../../reviews/e-commerce-video-content-understanding-via-vision-a-comprehensive-study-on-lip-reading-and-visual-sp/), [End-to-End Audio-Visual Speech Recognition with Conformers](../../reviews/end-to-end-audio-visual-speech-recognition-with-conformers/), [Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading](../../reviews/spatio-temporal-fusion-based-convolutional-sequence-learning-for-lip-reading/)

## sentence-lipreading-sequence-objective

- Table: [`sentence-lipreading-sequence-objective.csv`](sentence-lipreading-sequence-objective.csv) (7345 slot-filled, 633 pattern match, usual design in 291, 6 read in full)
- Inclusion rule: Studies that decode sentence-level or open-vocabulary speech from lip or face video (ledger names lip reading, VSR, AVSR or an LRS2/LRS3 benchmark together with sentence-level, continuous or open-vocabulary recognition), classified by the sequence objective their full text names: CTC, attention sequence-to-sequence, hybrid CTC/attention, HMM, or transducer. Boundary: isolated-word classification without a sentence-level result is excluded; audio-only ASR is out of scope; reviews count as pattern matches only; a study counts under every objective its text names (upper bound); versions of one study count once by key.
- Used in: [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../../reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/), [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../../reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/), [Deep Lip Reading: a comparison of models and an online application](../../reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application/), [Large-Scale Visual Speech Recognition](../../reviews/large-scale-visual-speech-recognition/), [LCANet: End-to-End Lipreading with Cascaded Attention-CTC](../../reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc/), [Lip Reading Sentences Using Deep Learning With Only Visual Cues](../../reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues/), [LipNet: End-to-End Sentence-level Lipreading](../../reviews/lipnet-end-to-end-sentence-level-lipreading/), [Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction](../../reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction/), [Recurrent Neural Network Transducer for Audio-Visual Speech Recognition](../../reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition/), [VALLR: Visual ASR Language Model for Lip Reading](../../reviews/vallr-visual-asr-language-model-for-lip-reading/)

## silent-command-activation

- Table: [`silent-command-activation.csv`](silent-command-activation.csv) (7345 slot-filled, 183 pattern match, usual design in 20, 1 read in full)
- Inclusion rule: Silent-speech, lip-reading and mouthed-speech studies (any signal) whose ledger names commands, interaction or an interface; the design compared is how a command utterance is started or segmented at use time: an explicit manual trigger (push-to-talk, button or screen tap, manual segmentation), a mouth or speech activity detector, a gaze or gesture trigger, or keyword spotting / a wake word. Boundary: a study counts under every design its full text (reference list removed) names (upper bound); offline corpora with pre-segmented clips have none; versions count once.
- Used in: [LipLearner: Customizable Silent Speech Interactions on Mobile Devices](../../reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices/)

## silent-emg-eeg-sentence-decoding-word-boundaries

- Table: [`silent-emg-eeg-sentence-decoding-word-boundaries.csv`](silent-emg-eeg-sentence-decoding-word-boundaries.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Silent-speech decoders from surface EMG (alone or with EEG) whose output is a word, syllable or character sequence or speech for phrases or sentences, scored by WER, CER or sentence accuracy; the design compared is how word boundaries in continuous signals are handled (HMM or CTC decoding, frame-wise synthesis, isolated-word or whole-utterance classification, or fixed windows labelled by assumed word position). Boundary: the 64 unique keyword-matched sEMG studies plus every sentence-level decoder the target cites; reviews, EEG perception studies, speech-to-EMG generation and system descriptions without a result are excluded; versions count once; prior = first public before 2025-04 (target first public 2025-10, Sensors 25:6168, 5 October 2025); [concurrent] = 2025-04 to 2026-04; [later] = after 2026-04.
- Used in: [Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model](../../reviews/sentence-level-silent-speech-recognition-using-a-wearable-emg-eeg-sensor-system-with-ai-driven-sensor-fusion-and-language-model/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Digital Voicing of Silent Speech |  |  |
| An Improved Model for Voicing Silent Speech |  |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion |  |  |
| Deep Speech Synthesis from Multimodal Articulatory Representations | 2024 |  |
| Non-invasive electromyographic speech neuroprosthesis: a geometric perspective | 2026 |  |
| Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture | 2007 |  |
| Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy | 2017 |  |
| Subvocal Speech Recognition via Close-Talk Microphone and Surface Electromyogram Using Deep Learning | 2017 |  |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography | 2008 |  |
| A Spectral Mapping Method for EMG-based Recognition of Silent Speech | 2010 |  |
| Session-Independent EMG-Based Speech Recognition | 2011 |  |
| Towards a Silent Speech Interface for Portuguese: Surface Electromyography and the nasality challenge | 2010 |  |
| doi-10.5220-0004252400890096 | 2013 |  |
| Towards a Practical Silent Speech Recognition System |  |  |
| Impact of Different Feedback Mechanisms in EMG-based Speech Recognition |  |  |
| Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition | 2010 |  |
| Towards Continuous Speech Recognition Using Surface Electromyography | 2006 |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography |  |  |
| BioKIT - real-time decoder for biosignal processing | 2014 |  |
| isca-toth09_interspeech |  |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition | 2007 |  |
| isca-wand09_interspeech |  |  |
| Investigations on Speaking Mode Discrepancies in EMG-based Speech Recognition |  |  |
| Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation |  |  |
| The EMG-UKA Corpus for Electromyographic Speech Processing |  |  |
| Deep Neural Network Frontend for Continuous EMG-based Speech Recognition |  |  |
| Domain-Adversarial Training for Session Independent EMG-based Speech Recognition |  |  |
| Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network | 2023 |  |

## silent-reading-word-decoder-contrastive-lm-target

- Table: [`silent-reading-word-decoder-contrastive-lm-target.csv`](silent-reading-word-decoder-contrastive-lm-target.csv) (7345 slot-filled, 22 pattern match, usual design in 16, 6 read in full)
- Inclusion rule: Same population and window as the M01 topic. Design compared: the decoding objective, either text generation from word-level EEG features (sequence-to-sequence, diffusion or CTC), closed-set classification, keyword classification followed by retrieval, or contrastive alignment of per-word brain windows to pretrained language-model embeddings with retrieval over candidate words, with or without a cross-word sequence model. Boundary: contrastive pretraining used only to initialise a text generator counts as text generation.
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

## speaker-recognition-from-articulation

- Table: [`speaker-recognition-from-articulation.csv`](speaker-recognition-from-articulation.csv) (7345 slot-filled, 58 pattern match, usual design in 34, 5 read in full)
- Inclusion rule: Studies that identify or verify the speaker (or subject) from a non-acoustic speech signal: lip or face motion video during speech, ultrasound, EMA, EMG, non-audible murmur or throat contact microphones, or EEG during speech tasks. Boundary: static face recognition without speech, acoustic-only speaker recognition, and identification used only as an auxiliary loss or nuisance factor are excluded; audio-visual fusion counts when the non-acoustic stream is scored on its own; versions count once.
- Used in: [Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces](../../reviews/neural-speaker-embeddings-for-ultrasound-based-silent-speech-interfaces/)

## speaker-variability-in-hand-crafted-lip-features

- Table: [`speaker-variability-in-hand-crafted-lip-features.csv`](speaker-variability-in-hand-crafted-lip-features.csv) (7345 slot-filled, 975 pattern match, usual design in 39, 4 read in full)
- Inclusion rule: Lip-reading, VSR or AVSR decoders of one filtered population (ledger names optical-camera input and a lip-reading, VSR or AVSR term, or the title names one; the group's 2009 GRID feature study added because its ledger names no modality), classified by the visual front end and speaker handling their main text names: AAM, DCT, LDA, LDA over stacked consecutive frames (HiLDA), per-speaker or feature-mean normalisation, and a speaker-independent (held-out-speaker) test. Boundary: a study counts under every design its main text names, related-work mentions included (upper bound); perception, synthesis, neuroimaging and survey items are excluded; versions count once; dated against the target's first public month 2010-09.
- Used in: [Improving Visual Features for Lip-reading](../../reviews/improving-visual-features-for-lip-reading/)

## speech-eeg-non-activity-state-labels

- Table: [`speech-eeg-non-activity-state-labels.csv`](speech-eeg-non-activity-state-labels.csv) (7345 slot-filled, 16 pattern match, usual design in 9, 5 read in full)
- Inclusion rule: Scalp-EEG decoders of speech units (imagined, heard or spoken) first public before 2025-02 (target first public 2025-08; [concurrent] 2025-02 to 2026-02), taken from every KARA ONE decoder in the collection (keyword matches for KARA ONE or Zhao and Rudzicz, plus the KARA ONE decoders of the published KARA ONE topic table), the authors' own earlier speech-EEG decoders, and every EEG speech decoder the target cites; reviews, dataset papers, intracranial and EMG studies and neurophysiology without a decoder excluded; versions merged by title. Design compared: whether the decoder labels non-activity or silence states inside the trial (before, between or after units), treats rest as a separate trial-level class, or labels the whole imagery or stimulus window with its prompt. Boundary: a CTC blank token is not a non-activity state.
- Used in: [Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling](../../reviews/enhancing-syllabic-recognition-via-speech-eeg-phase-analysis-and-non-activity-state-modeling/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts |  |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks |  |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition | 2022 |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| Decoding imagined speech with delay differential analysis |  |  |
| The Sound of Silence in EEG - Cognitive voice activity detection |  |  |
| The Sound of Silence in EEG -- Cognitive voice activity detection |  |  |
| Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction |  |  |
| Classifying phonological categories in imagined and articulated speech |  |  |
| Hernandez-Galvan et al. 2023, few-shot KARA ONE decoder |  |  |
| An Empirical Study of Speech Processing in the Brain by Analyzing the Temporal Syllable Structure in Speech-input Induced EEG |  |  |
| Neural Speech Decoding During Audition, Imagination and Production |  |  |
| Harnessing the Multi-Phasal Nature of Speech-EEG for Enhancing Imagined Speech Recognition |  |  |

## speech-feature-encoding-model

- Table: [`speech-feature-encoding-model.csv`](speech-feature-encoding-model.csv) (7345 slot-filled, 137 pattern match, usual design in 124, 3 read in full)
- Inclusion rule: Studies that fit forward encoding models (TRF, mTRF, linear or nonlinear regression from time-varying speech features to a recorded biosignal: EEG, MEG, ECoG, EMG, fMRI) and evaluate them on held-out data, classified by the predictor feature space (acoustic, phonetic/phoneme, articulatory). Boundary: pure decoding (signal to features) studies, source-localisation forward models and acoustic-only articulatory inversion are excluded when read; a study can use several feature spaces; versions count once.
- Used in: [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../../reviews/comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/)

## speech-neural-decoder-reservoir-computing

- Table: [`speech-neural-decoder-reservoir-computing.csv`](speech-neural-decoder-reservoir-computing.csv) (7345 slot-filled, 4 pattern match, usual design in 5, 5 read in full)
- Inclusion rule: Decoders of speech (imagined, inner, overt or heard) from neural signals whose classifier or encoder is a reservoir (echo state network, liquid state machine, or other fixed random recurrent network with a trained readout); for the usual design, every decoder evaluated on the same challenge recordings. Boundary: reservoirs named only in related work or reference lists, reservoirs on audio or video, non-speech EEG tasks and reviews are excluded; versions count once. prior = first public before 2024-12; [concurrent] 2024-12 to 2025-12 (target first public 2025-06, version of record); [later] after 2025-12
- Used in: [Inner Speech Recognition Using EEG Signals with Reservoir Computing](../../reviews/inner-speech-recognition-using-eeg-signals-with-reservoir-computing/)

## speech-signal-verification-model

- Table: [`speech-signal-verification-model.csv`](speech-signal-verification-model.csv) (7345 slot-filled, 75 pattern match, usual design in 37, 4 read in full)
- Inclusion rule: Same verification population as the M03 topic; the design compared is the identity model: GMM/HMM classifiers, GMM-UBM or i-/x-vector back-ends, metric-learning embeddings (triplet, contrastive, angular margin, siamese), cross-modal alignment between two streams, and a multi-task or shared encoder that also serves content recognition. Boundary: a study counts under every design its full text names (upper bound); a related-work mention counts as a match.
- Used in: [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../../reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/)

## spiking-neural-network-decoder

- Table: [`spiking-neural-network-decoder.csv`](spiking-neural-network-decoder.csv) (7345 slot-filled, 29 pattern match, usual design in 3, 3 read in full)
- Inclusion rule: Studies that decode speech, language or other neural or articulatory signals with a spiking neural network (leaky integrate-and-fire, Izhikevich or other spiking units, in software or on neuromorphic hardware) as the classifier or encoder. Boundary: 'SNN' meaning Siamese network and the SNNS simulator are pattern matches only; reviews, editorials and neuromorphic sensing without a spiking decoder are excluded; versions of one study count once.
- Used in: [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../../reviews/eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/)

## subword-unit-text-decoding-with-lexicon

- Table: [`subword-unit-text-decoding-with-lexicon.csv`](subword-unit-text-decoding-with-lexicon.csv) (7345 slot-filled, 102 pattern match, usual design in 47, 4 read in full)
- Inclusion rule: Studies whose ledger records a recognition-to-text decoder for a speech-related signal (any modality: EMG, ECoG, intracortical, EEG, video, ultrasound, NAM) and names phones, a lexicon/dictionary, an n-gram/language model, an HMM or CTC; the design compared is how sub-word units become words: HMM/GMM phone models with a pronunciation dictionary and n-gram LM, CTC-trained neural networks, or LLM rescoring. Boundary: a study counts under every design its full text names (upper bound); closed-set word classifiers without a recognition-to-text route are outside; versions once.
- Used in: [Brain-to-text: decoding spoken phrases from phone representations in the brain](../../reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain/)

## ten-phrase-lipreading-temporal-model-and-test-split

- Table: [`ten-phrase-lipreading-temporal-model-and-test-split.csv`](ten-phrase-lipreading-temporal-model-and-test-split.csv) (7345 slot-filled, 90 pattern match, usual design in 12, 4 read in full)
- Inclusion rule: Recognizers that report a visual-only classification accuracy of their own for the ten OuluVS2 phrases, recorded in OuluVS2 itself or in the iBUG normal/whispered/silent corpus that reuses them, merged by real title; each labelled by how the decision uses the frames of an utterance (temporal back end, multi-frame or concatenated-frame input, or independent single frames) and by how the test set is separated. Boundary: digit, sentence or viseme tasks, audio-visual recognition, speech synthesis, frontalization studies without a phrase accuracy, comparison-table and related-work mentions, and surveys are excluded. Dated against the target first public month 2025-09: prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after. The same population carries the M12 split labels.
- Used in: [Lip Reading to Distinguish Phrases Using Squeezenet](../../reviews/lip-reading-to-distinguish-phrases-using-squeezenet/)

| Paper | Year | Evidence |
| --- | --- | --- |
| End-To-End Visual Speech Recognition With LSTMs |  |  |
| End-to-End Multi-View Lipreading |  |  |
| End-to-End Audiovisual Fusion with LSTMs |  |  |
| Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System |  |  |
| Combining Multiple Views for Visual Speech Recognition |  |  |
| Visual-Only Recognition of Normal, Whispered and Silent Speech |  |  |
| Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition |  |  |
| End-to-End Visual Speech Recognition for Small-Scale Datasets |  |  |
| Multi-Perspective LSTM for Joint Visual Representation Learning |  |  |
| Lip Reading in the Wild |  |  |
| Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images |  |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition |  |  |

## text-and-video-to-speech-decoder

- Table: [`text-and-video-to-speech-decoder.csv`](text-and-video-to-speech-decoder.csv) (7345 slot-filled, 9 pattern match, usual design in 5, 4 read in full)
- Inclusion rule: Studies that synthesize a speech waveform from talking-face or lip video together with text: the script given as input (visual TTS, automated video or movie dubbing) or text predicted by a lip reader and used to condition synthesis (text-aware video-to-speech). Boundary: plain video-to-speech without any text conditioning, talking-head generation (speech or text to face video), audio-visual recognition, and cascades that only run an off-the-shelf TTS on lip-read text without using the video in synthesis are excluded; versions of one study count once; design counts are full-text pattern counts (upper bound, related-work mentions included).
- Used in: [VSpeechLM: A Visual Speech Language Model for Visual Text-to-Speech Task](../../reviews/vspeechlm-a-visual-speech-language-model-for-visual-text-to-speech-task/), [Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning](../../reviews/watch-your-speech-text-aware-video-to-speech-synthesis-with-textual-conditioning/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading |  |  |
| Towards Accurate Lip-to-Speech Synthesis in-the-Wild | 2023 |  |
| VSpeechLM: A Visual Speech Language Model for Visual Text-to-Speech Task | 2025 |  |
| FunCineForge: A Unified Dataset Toolkit and Model for Zero-Shot Movie Dubbing in Diverse Cinematic Scenes | 2026 |  |
| DiFlowDubber: Discrete Flow Matching for Automated Video Dubbing via Cross-Modal Alignment and Synchronization | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |

## thinking-out-loud-inner-speech-decoder-family

- Table: [`thinking-out-loud-inner-speech-decoder-family.csv`](thinking-out-loud-inner-speech-decoder-family.csv) (7345 slot-filled, 23 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: Decoders evaluated on the Thinking Out Loud four-word inner-speech recordings (Nieto et al., OpenNeuro ds003626), any decoder and any condition subset; versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded. prior = first public before 2025-10-07; [concurrent] 2025-10-07 to 2026-10-07 (target first public 2026-04-07, Research Square v1); [later] after 2026-10-07. van den Berg et al. 2021 (EEGNet, cited by the target) has no source text and is counted as prior, unclassified for partition. Design compared: decoder family: hand-crafted features with a shallow classifier (SVM, kNN, logistic regression, tree ensembles); convolutional or hybrid network; recurrent network; network with self-attention or transformer layers; and whether several classifiers are combined by voting, stacking or weighting. Boundary: baselines count only when they are the study's own runs.
- Used in: [Comparison of Lightweight EEG Pipelines for Silent Speech Interfaces](../../reviews/comparison-of-lightweight-eeg-pipelines-for-silent-speech-interfaces/), [Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model](../../reviews/constructing-differential-entropy-feature-graphs-with-prior-knowledge-for-inner-speech-eeg-analysis/), [Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach](../../reviews/decoding-brain-signals-for-inner-speech-eeg-signal-sub-band-decomposition-and-machine-learning-appro/), [EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model](../../reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea/), [Inner Speech Classification Using Deep Learning Techniques for EEG-Based Brain-Computer Interfaces](../../reviews/inner-speech-classification-using-deep-learning-techniques-for-eeg-based-brain-computer-interfaces/), [Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects](../../reviews/stochasticity-as-a-solution-for-overfitting-a-new-model-and-comparative-study-on-non-invasive-eeg-pr/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Inner speech recognition through electroencephalographic signals |  |  |
| Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation |  |  |
| BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding | 2026 |  |
| Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model | 2026 |  |
| Exploring inter-trial coherence for inner speech classification in EEG-based brain-computer interface |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach | 2026 |  |
| Stochasticity as a solution for overfitting-A new model and comparative study on non-invasive EEG prospects | 2025 |  |
| STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition | 2025 |  |
| A hybrid neural network based on the small-world network for inner speech recognition | 2024 |  |
| Researching The Viability of Speech Imagery as a BCI Paradigm | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model (v3; 2 approved with reservations) | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition | 2025 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |
| Does spoken speech teach imagined speech? Leakage-controlled linear baselines on three public datasets (sEMG + EEG) |  |  |
| Does spoken speech teach imagined speech? Leakage-controlled linear baselines on three public datasets (sEMG + EEG) | 2026 |  |
| Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model | 2026 |  |
| Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects | 2025 |  |
| Stochasticity as a solution for overfitting: non-invasive EEG imagined speech | 2025 |  |

## tongue-lip-image-fusion-for-recognition

- Table: [`tongue-lip-image-fusion-for-recognition.csv`](tongue-lip-image-fusion-for-recognition.csv) (7345 slot-filled, 65 pattern match, usual design in 17, 5 read in full)
- Inclusion rule: Include studies that recognize phones, words or sentences as text from ultrasound tongue images together with lip video (frontal or profile), silent or audible articulation, and report a recognition error or accuracy; classify how the two image streams are combined. Boundary: exclude ultrasound-only or lips-only recognizers, articulatory-to-acoustic synthesis without a recognition score of its own, speech enhancement, synchronisation, contour tracking, phonetics and clinical studies, reviews, and studies with no ultrasound tongue input; count versions once.
- Used in: [Silent speech recognition using visual cascading fusion of tongue-lip movements based on pre-trained and fine-tuned model](../../reviews/silent-speech-recognition-using-visual-cascading-fusion-of-tongue-lip-movements-based-on-pre-trained/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Updating the silent speech challenge benchmark with deep learning |  |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| Silent versus modal multi-speaker speech recognition from ultrasound and video |  |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Updating the Silent Speech Challenge benchmark with deep learning | 2018 |  |
| TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos | 2021 |  |
| Silent versus Modal Multi-Speaker Speech Recognition from Ultrasound and Video | 2021 |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  |  |
| SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition |  |  |
| Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition | 2017 |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video | 2023 |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface | 2011 |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model |  |  |
| isca-florescu10 |  |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition   from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| isca-hueber08_interspeech |  |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| isca-hueber08b_interspeech |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| isca-hueber09_interspeech |  |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge |  |  |
| Silent versus modal multi-speaker speech recognition from ultrasound and video | 2021 |  |
| isca-ribeiro21_interspeech |  |  |
| Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging | 2011 |  |
| SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition | 2022 |  |
| Li 2019 |  |  |
| Comparison of DCT and autoencoder-based features for DNN-HMM multimodal silent speech recognition (Liu et al., ISCSLP 2016) |  |  |

## ultrasound-image-sequence-temporal-layer

- Table: [`ultrasound-image-sequence-temporal-layer.csv`](ultrasound-image-sequence-temporal-layer.csv) (7345 slot-filled, 148 pattern match, usual design in 27, 4 read in full)
- Inclusion rule: Include studies whose ledger lists ultrasound imaging as an input modality and classify, by full-text pattern (reference list removed), how the network integrates a sequence of ultrasound frames over time: 3D (spatiotemporal) convolution, a CNN followed by a recurrent layer, ConvLSTM, or Transformer/Conformer attention. Boundary: mentions in related work, reviews, theses and tasks other than speech output (contour tracking, image prediction, recognition) still count as pattern matches, an upper bound; ConvLSTM hits were classified in context; versions count once by key.
- Used in: [Convolutional Neural Network-Based Age Estimation Using B-Mode Ultrasound Tongue Image](../../reviews/convolutional-neural-network-based-age-estimation-using-b-mode-ultrasound-tongue-image/), [Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks](../../reviews/improved-processing-of-ultrasound-tongue-videos-by-combining-convlstm-and-3d-convolutional-networks/), [Ultra2Speech - A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images](../../reviews/ultra2speech-a-deep-learning-framework-for-formant-frequency-estimation-and-tracking-from-ultrasound-tongue-images/)

## ultrasound-to-speech-acoustic-target

- Table: [`ultrasound-to-speech-acoustic-target.csv`](ultrasound-to-speech-acoustic-target.csv) (7345 slot-filled, 50 pattern match, usual design in 35, 7 read in full)
- Inclusion rule: Include studies whose ledger lists ultrasound imaging as input and speech synthesis, a vocoder or an acoustic/formant output, and classify by full-text pattern (whole text, related-work mentions included, so counts are upper bounds) the acoustic representation the network is trained to predict: vocoder spectral parameters (MGC-LSP, mel-cepstrum, MFCC), mel-spectrogram, formant frequencies. Boundary: reviews and corpus papers count as pattern matches; a hit on 'formant' in related work or as an analysis feature is not a formant target unless the snippet shows prediction; versions count once by key.
- Used in: [Ultra2Speech - A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images](../../reviews/ultra2speech-a-deep-learning-framework-for-formant-frequency-estimation-and-tracking-from-ultrasound-tongue-images/)

## ultrasound-to-speech-network-architecture

- Table: [`ultrasound-to-speech-network-architecture.csv`](ultrasound-to-speech-network-architecture.csv) (7345 slot-filled, 51 pattern match, usual design in 37, 4 read in full)
- Inclusion rule: Include studies that map ultrasound tongue images (with or without lip video) to acoustic features or a waveform with a trained network, and name the mapping architecture. Boundary: exclude ultrasound-to-text recognition without synthesis, contour tracking, ultrasound prediction from other signals and reviews (they inflate the pattern match, an upper bound); spatial transformer networks count as CNNs, not as attention models; count versions once by key.
- Used in: [3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces](../../reviews/3d-convolutional-neural-networks-for-ultrasound-based-silent-speech-interfaces/), [Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks](../../reviews/adaptation-of-tongue-ultrasound-based-silent-speech-interfaces-using-spatial-transformer-networks/), [Conformer-based Ultrasound-to-Speech Conversion](../../reviews/conformer-based-ultrasound-to-speech-conversion/), [DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface](../../reviews/dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface/), [Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks](../../reviews/improved-processing-of-ultrasound-tongue-videos-by-combining-convlstm-and-3d-convolutional-networks/), [SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks](../../reviews/sottovoce/), [Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input](../../reviews/speech-synthesis-from-text-and-ultrasound-tongue-image-based-articulatory-input/), [Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM](../../reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm/), [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../../reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Improving Neural Silent Speech Interface Models by Adversarial Training |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| doi-10.1587-transinf.2021edp7090 | 2021 |  |
| doi-10.1609-aaai.v35i16.17693 | 2021 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis | 2020 |  |
| isca-csapo20b_interspeech |  |  |
| isca-hueber08_interspeech |  |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces |  |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Improving Neural Silent Speech Interface Models by Adversarial Training |  |  |
| Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| doi-10.1609-aaai.v35i16.17693 | 2021 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis | 2020 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces |  |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Exploring Language Dependency in Ultrasound-to-Speech Synthesis | 2025 |  |
| On the Role of the Tongue Region in Ultrasound-to-Acoustic Mapping | 2026 |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Ultra2Speech -- A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images |  |  |

## ultrasound-to-speech-temporal-self-attention

- Table: [`ultrasound-to-speech-temporal-self-attention.csv`](ultrasound-to-speech-temporal-self-attention.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Studies that map ultrasound tongue images (with or without lip video) to acoustic features or speech with a trained model, first public before 2026-03 (prior) or 2026-03 to 2027-03 ([concurrent]); the population and include decisions of the ultrasound-to-speech topic tables (34 prior studies with source text), plus works the target cites and works outside the collection found by title search. Design compared: how the mapping network integrates the frame sequence (learned temporal layer over frames: 3D convolution, ConvLSTM or convolution followed by a recurrent layer; self-attention over frames: Transformer or Conformer). Boundary: spatial transformer networks (an affine input warp) and cross-attention decoders that align to a text or articulatory sequence (TaLNet's forced attention) do not count as self-attention over frames; recognition-only, enhancement, inversion and reviews excluded; versions counted once.
- Used in: [Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers](../../reviews/tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Eigentongue feature extraction for an ultrasound-based silent speech interface |  |  |
| Ouisper: corpus based synthesis driven by articulatory data |  |  |
| Towards a segmental vocoder driven by ultrasound and optical images of the tongue and lips |  |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Statistical mapping between articulatory and acoustic data for an ultrasound-based silent speech interface |  |  |
| Continuous articulatory-to-acoustic mapping using phone-based trajectory HMM for a silent speech interface |  |  |
| Statistical conversion of silent articulation into audible speech using full-covariance HMM |  |  |
| An articulatory-based singing voice synthesis using tongue and lips imaging |  |  |
| DNN-based ultrasound-to-speech conversion for a silent speech interface |  |  |
| Multi-task learning of speech recognition and speech synthesis parameters for ultrasound-based silent speech interfaces |  |  |
| F0 estimation for DNN-based ultrasound silent speech interfaces |  |  |
| SottoVoce: an ultrasound imaging-based silent speech interaction using deep neural networks |  |  |
| Autoencoder-based articulatory-to-acoustic mapping for ultrasound silent speech interfaces |  |  |
| Ultrasound-based silent speech interface built on a continuous vocoder |  |  |
| Ultra2Speech: a deep learning framework for formant frequency estimation and tracking from ultrasound tongue images |  |  |
| Ultrasound-based articulatory-to-acoustic mapping with WaveGlow speech synthesis |  |  |
| Applying DNN adaptation to reduce the session dependency of ultrasound tongue imaging-based silent speech interfaces |  |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| TaLNet: voice reconstruction from tongue and lip articulation with transfer learning from text-to-speech synthesis |  |  |
| 3D convolutional neural networks for ultrasound-based silent speech interfaces |  |  |
| Improving neural silent speech interface models by adversarial training |  |  |
| Voice activity detection for ultrasound-based silent speech interfaces using convolutional neural networks |  |  |
| Neural speaker embeddings for ultrasound-based silent speech interfaces |  |  |
| Speech synthesis from text and ultrasound tongue image-based articulatory input |  |  |
| Adaptation of Tacotron2-based text-to-speech for articulatory-to-acoustic mapping using ultrasound tongue imaging |  |  |
| Representation learning of tongue dynamics for a silent speech interface |  |  |
| Improved processing of ultrasound tongue videos by combining ConvLSTM and 3D convolutional networks |  |  |
| Optimizing the ultrasound tongue image representation for residual network-based articulatory-to-acoustic mapping |  |  |
| Speech reconstruction from silent tongue and lip articulation by pseudo target generation and domain adversarial training |  |  |
| Adaptation of tongue ultrasound-based silent speech interfaces using spatial transformer networks |  |  |
| Data augmentation methods on ultrasound tongue images for articulation-to-speech synthesis |  |  |
| End-to-end Mandarin speech reconstruction based on ultrasound tongue images using deep learning |  |  |
| Conformer-based ultrasound-to-speech conversion |  |  |
| Exploring language dependency in ultrasound-to-speech synthesis |  |  |
| Speech synthesis from real time ultrasound images of the tongue (Denby and Stone, ICASSP 2004) |  |  |
| Prospects for a silent speech interface using ultrasound imaging (Denby et al., ICASSP 2006) |  |  |
| Ultrasound-based silent speech interface using convolutional and recurrent neural networks (Juanpere and Csapo, Acta Acustica 2019) |  |  |
| Speech reconstruction from silent lip and tongue articulation by diffusion models and text-guided pseudo target generation (Zheng et al., ACM Multimedia 2024) |  |  |
| How silent are silent speech interfaces? Speech reconstruction from whispered and silent ultrasound tongue images (Gosztolya et al., SSW 2025) |  |  |
| On the role of the tongue region in ultrasound-to-acoustic mapping |  |  |

## ultrasound-tongue-contour-extraction

- Table: [`ultrasound-tongue-contour-extraction.csv`](ultrasound-tongue-contour-extraction.csv) (7345 slot-filled, 48 pattern match, usual design in 1, 3 read in full)
- Inclusion rule: Include methods or tool evaluations that extract or track the tongue surface (contour, segmentation mask, keypoints or speckle-tracked surface points) from ultrasound tongue images, any year. Boundary: exclude phonetic studies that only use traced contours as measurements, decoders that consume contours or images, reviews and datasets, and contour prediction from non-ultrasound inputs (pellets, EMA, formants); count versions once by title.
- Used in: [Contour-based 3D tongue motion visualization using ultrasound image sequences](../../reviews/contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences/), [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../../reviews/ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Contour-based 3D tongue motion visualization using ultrasound image sequences |  |  |
| BowNet: Dilated Convolution Neural Network for Ultrasound Tongue Contour Extraction |  |  |
| Transfer Learning for Ultrasound Tongue Contour Extraction with Different Domains |  |  |
| A CNN-based tool for automatic tongue contour tracking in ultrasound images |  |  |
| IrisNet: Deep Learning for Automatic and Real-time Tongue Contour Tracking in Ultrasound Video Data using Peripheral Vision |  |  |
| Deep Learning for Automatic Tracking of Tongue Surface in Real-time Ultrasound Videos, Landmarks instead of Contours |  |  |
| UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions | 2025 |  |
| DUALCO-TRAIN: CROSS-DATASET ULTRASOUND TONGUE SEGMENTATION UNDER EXTREME DATA SCARCITY | 2026 |  |
| Tongue Tracking in Ultrasound Images using EigenTongue Decomposition and Artificial Neural Networks |  |  |
| Beyond the Edge: Markerless Pose Estimation of Speech Articulators from Ultrasound and Camera Images Using DeepLabCut | 2022 |  |
| Error analysis of extracted tongue contours from 2D ultrasound images | 2015 |  |
| Tongue Tracking in Ultrasound Images using EigenTongue Decomposition and Artificial Neural Networks |  |  |
| Robust tongue tracking in ultrasound images: a multi-hypothesis approach | 2015 |  |
| 3d tongue motion visualization based on ultrasound image sequences | 2014 |  |
| Improving ultrasound pose estimation accuracy by training on co-registered EMA data | 2024 |  |

## ultrasound-tongue-image-features

- Table: [`ultrasound-tongue-image-features.csv`](ultrasound-tongue-image-features.csv) (7345 slot-filled, 39 pattern match, usual design in 32, 3 read in full)
- Inclusion rule: Include studies that compress ultrasound tongue images (with or without lip images) into feature vectors for recognition, synthesis or articulatory mapping by DCT, PCA/EigenTongues, autoencoders or learned CNN encoders. Boundary: exclude contour-only tracking without a feature vector used downstream, raw-image end-to-end models with no stated feature stage, and reviews; count versions once.
- Used in: [Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces](../../reviews/autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces/), [Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction](../../reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction/), [DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface](../../reviews/dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface/), [Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface](../../reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface/), [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../../reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/), [Updating the Silent Speech Challenge benchmark with deep learning](../../reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| doi-10.1609-aaai.v35i16.17693 | 2021 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface |  |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface |  |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Exploring Language Dependency in Ultrasound-to-Speech Synthesis | 2025 |  |
| On the Role of the Tongue Region in Ultrasound-to-Acoustic Mapping | 2026 |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| Improving Neural Silent Speech Interface Models by Adversarial Training |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Ultra2Speech -- A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images |  |  |
| Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks |  |  |

## ultrasound-tongue-speech-recognition

- Table: [`ultrasound-tongue-speech-recognition.csv`](ultrasound-tongue-speech-recognition.csv) (7345 slot-filled, 38 pattern match, usual design in 15, 5 read in full)
- Inclusion rule: Include studies that recognize phones, words or sentences as text from ultrasound tongue images, with or without lip video, in silent or vocalized articulation, and report a recognition error or accuracy. Boundary: exclude ultrasound-to-speech synthesis without a recognition score, tongue contour tracking or clinical phonetics, reviews and surveys (counted in the pattern match but not as designs), and recognition from lips only; count versions once.
- Used in: [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../../reviews/feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/), [Silent versus modal multi-speaker speech recognition from ultrasound and video](../../reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video/), [Updating the Silent Speech Challenge benchmark with deep learning](../../reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning/)

## ultrasound-tongue-to-speech-synthesis

- Table: [`ultrasound-tongue-to-speech-synthesis.csv`](ultrasound-tongue-to-speech-synthesis.csv) (7345 slot-filled, 51 pattern match, usual design in 34, 3 read in full)
- Inclusion rule: Include studies that synthesize a speech waveform or vocoder/spectral features from ultrasound tongue images (with or without lip video), and name the acoustic representation and the waveform generator. Boundary: exclude ultrasound-to-text recognition without synthesis, tongue contour tracking, ultrasound prediction from other signals, and reviews (they inflate the pattern match, an upper bound); count versions once by key.
- Used in: [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../../reviews/ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/), [Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder](../../reviews/ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder/)

## unl-conicet-imagined-speech-classification

- Table: [`unl-conicet-imagined-speech-classification.csv`](unl-conicet-imagined-speech-classification.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders evaluated on the UNL-CONICET imagined-speech EEG recordings (six Spanish words, five Spanish vowels, 15 participants, six electrodes) with multi-class accuracy per class set; boundary: binary word-pair results, pairwise balanced accuracy and 11-target pooling are reported separately and never compared with six-class or five-class accuracy as like-for-like; reviews and dataset descriptions without a decoder excluded.
- Used in: [Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG](../../reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning | 2020 |  |

## video-to-speech-acoustic-route-and-grid-result

- Table: [`video-to-speech-acoustic-route-and-grid-result.csv`](video-to-speech-acoustic-route-and-grid-result.csv) (7345 slot-filled, 165 pattern match, usual design in 5, 7 read in full)
- Inclusion rule: Video-to-speech synthesizers (speech generated from lip or face video alone at test) among the 165 keyword-matched studies of the video-to-speech topic, first public before 2019-10 (prior to the target's arXiv v1, 2020-04-06, minus six months; [concurrent] 2019-10 to 2020-10), classified in the text by acoustic route: parametric vocoder features (STRAIGHT, LPC/LSP, WORLD), spectrogram turned into a waveform by a separate algorithm, direct waveform output, or a neural vocoder. Boundary: audio input at test (enhancement, separation, inpainting), face or lip generation, other sensors, text-driven synthesis and surveys excluded; versions of one system counted once; systems cited by the target but absent from the collection counted as prior, unclassified.
- Used in: [Vocoder-Based Speech Synthesis from Silent Videos](../../reviews/vocoder-based-speech-synthesis-from-silent-videos/)

## video-to-speech-flow-matching-decoder

- Table: [`video-to-speech-flow-matching-decoder.csv`](video-to-speech-flow-matching-decoder.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: The 54 video-to-speech systems of the shared population (speech synthesized from talking-face or lip video, audio muted at test), classified in the main text by how the acoustic decoder models the one-to-many mapping: flow matching or rectified flow, normalizing flow decoder or post-net, diffusion, adversarial training with a discriminator, classifier-free guidance. Boundary: a system counts under every design its main text names (upper bound, related-work mentions included); audio-visual enhancement with noisy audio at test, talking-head generation and other tasks excluded; versions once.
- Used in: [From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech](../../reviews/from-faces-to-voices-learning-hierarchical-representations-for-high-quality-video-to-speech/), [V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow](../../reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow/)

## video-to-speech-one-to-many-decoder

- Table: [`video-to-speech-one-to-many-decoder.csv`](video-to-speech-one-to-many-decoder.csv) (7345 slot-filled, 165 pattern match, usual design in 54, 4 read in full)
- Inclusion rule: Include the video-to-speech population of components/M06/video-to-speech-synthesis (speech waveform synthesized from talking-face or lip video, audio muted at test) and classify, from the full text with the reference list removed, how the acoustic decoder handles the one-to-many mapping: explicit pitch or energy (variance) predictors, flow-based decoders (normalizing flow, flow matching, rectified flow), diffusion decoders, adversarial training with a discriminator, and self-supervised speech-unit conditioning. Boundary: a study counts under every design its text names (upper bound; related-work mentions included); audio-visual enhancement with noisy audio at test, talking-head generation and video-to-text-to-TTS pipelines excluded; versions counted once.
- Used in: [DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding](../../reviews/diffv2s-diffusion-based-video-to-speech-synthesis-with-vision-guided-speaker-embedding/), [Hierarchical Codec Diffusion for Video-to-Speech Generation](../../reviews/hierarchical-codec-diffusion-for-video-to-speech-generation/), [Let There Be Sound: Reconstructing High Quality Speech from Silent Videos](../../reviews/let-there-be-sound-reconstructing-high-quality-speech-from-silent-videos/), [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../../reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/), [LipDiffuser: Lip-to-Speech Generation with Conditional Diffusion Models](../../reviews/lipdiffuser-lip-to-speech-generation-with-conditional-diffusion-models/), [LipSody: Lip-to-Speech Synthesis with Enhanced Prosody Consistency](../../reviews/lipsody-lip-to-speech-synthesis-with-enhanced-prosody-consistency/), [LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading](../../reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading/), [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../../reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/), [RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling](../../reviews/resound-speech-reconstruction-from-silent-videos-via-acoustic-semantic-decomposed-modeling/), [SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis](../../reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis/), [VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion](../../reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild | 2022 | Sec. 3.2.3; Sec. 3.2.6 |

## video-to-speech-synthesis

- Table: [`video-to-speech-synthesis.csv`](video-to-speech-synthesis.csv) (7345 slot-filled, 165 pattern match, usual design in 49, 3 read in full)
- Inclusion rule: Include studies that synthesize a speech waveform from video of the talking face or lips (silent or with audio muted at test) and report the acoustic representation and how it is turned into a waveform. Boundary: exclude audio-visual speech enhancement or separation that takes noisy audio at test, talking-head generation (speech to video), text-only lip reading and video-to-text-to-TTS pipelines; count versions of one study once.
- Used in: [Audio-visual video-to-speech synthesis with synthesized input audio](../../reviews/audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/), [Beyond Intelligibility: Minute-Long Lip-to-Speech](../../reviews/beyond-intelligibility-minute-long-lip-to-speech/), [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../../reviews/fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/), [Generating Intelligible Audio Speech From Visual Speech](../../reviews/generating-intelligible-audio-speech-from-visual-speech/), [Improved Speech Reconstruction from Silent Video](../../reviews/improved-speech-reconstruction-from-silent-video/), [Intelligible Lip-to-Speech Synthesis with Speech Units](../../reviews/intelligible-lip-to-speech-synthesis-with-speech-units/), [Large-scale unsupervised audio pre-training for video-to-speech synthesis](../../reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis/), [Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis](../../reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis/), [Lip to Speech Synthesis with Visual Context Attentional GAN](../../reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan/), [Lip2AudSpec: Speech Reconstruction from Silent Lip Movements Video](../../reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video/), [Lipper: Synthesizing Thy Speech using Multi-View Lipreading](../../reviews/lipper-synthesizing-thy-speech-using-multi-view-lipreading/), [Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video](../../reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video/), [NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing](../../reviews/naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita/), [Reconstructing intelligible audio speech from visual speech features](../../reviews/reconstructing-intelligible-audio-speech-from-visual-speech-features/), [RobustL2S: Speaker-Specific Lip-to-Speech Synthesis exploiting Self-Supervised Representations](../../reviews/robustl2s-speaker-specific-lip-to-speech-synthesis-exploiting-self-supervised-representations/), [SVTS: Scalable Video-to-Speech Synthesis](../../reviews/svts-scalable-video-to-speech-synthesis/), [Vid2speech: Speech Reconstruction from Silent Video](../../reviews/vid2speech-speech-reconstruction-from-silent-video/), [Video-Driven Speech Reconstruction using Generative Adversarial Networks](../../reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks/), [Vocoder-Based Speech Synthesis from Silent Videos](../../reviews/vocoder-based-speech-synthesis-from-silent-videos/), [Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control](../../reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control/)

## visual-dct-coefficient-selection

- Table: [`visual-dct-coefficient-selection.csv`](visual-dct-coefficient-selection.csv) (7345 slot-filled, 975 pattern match, usual design in 4, 6 read in full)
- Inclusion rule: Visual-only or audio-visual speech recognizers of the population above, first public before 2002-03, each labelled from its own method section by visual feature family (appearance from mouth-region pixels, including DCT; or shape and contour parameters only) and, for DCT front ends, by the rule that selects or reduces the coefficients (highest energy over training data, highest variance, variance relative to the mean, PCA or LDA over all coefficients). Boundary: features only cited in related work do not count; a study with both shape and appearance features counts as appearance; DCT followed by LDA counts under its first selection rule; perception, synthesis, tracking-only and corpus papers excluded; versions merged.
- Used in: [DCT-based video features for audio-visual speech recognition](../../reviews/dct-based-video-features-for-audio-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Diffusion Network Approach to Visual Speech Recognition | 1999 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| A multiple deformable template approach for visual speech recognition |  |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Lip-reading based on a fully automatic statistical model |  |  |
| See me, hear me: integrating automatic speech recognition and lip-reading |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| Towards robust lipreading |  |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| isca-matthews98_avsp |  |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Automatic speechreading of impaired speech | 2001 |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Lip-reading of Japanese Vowels Using Neural Networks |  |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| Using Aerial and Geometric Features in Automatic Lip-reading |  |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| Lip Location Normalized Training for Visual Speech Recognition | 2000 |  |
| Adaptive determination of audio and visual weights for automatic speech recognition |  |  |
| An image transform approach for HMM based automatic lipreading |  |  |
| On the integration of auditory and visual parameters in an HMM-based ASR |  |  |
| Adaptive fusion of acoustic and visual sources for automatic speech recognition |  |  |
| Optimal weighting of posteriors for audio-visual speech recognition |  |  |
| Speechreading using shape and intensity information |  |  |
| isca-baldwin99_avsp |  |  |
| isca-niyogi99_avsp |  |  |

## visual-frontend-spatial-pooling

- Table: [`visual-frontend-spatial-pooling.csv`](visual-frontend-spatial-pooling.csv) (7345 slot-filled, 1116 pattern match, usual design in 254, 5 read in full)
- Inclusion rule: Visual or audio-visual speech recognition studies (lip reading, VSR, AVSR; word or sentence level) whose ledger names lip reading, VSR, AVSR or an LRS/LRW benchmark. The design compared is how the per-frame spatial feature map of the visual front-end is reduced to a vector: global average pooling (or flatten) after a CNN/ResNet trunk, versus learned spatial attention or transformer pooling over the map. Boundary: temporal attention alone, attention used for audio-visual fusion, and ROI cropping are not spatial pooling; reviews count as pattern matches only; versions of one study count once.
- Used in: [GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition](../../reviews/glip-a-global-local-integrated-progressive-framework-for-robust-visual-speech-recognition/), [Sub-word Level Lip Reading With Visual Attention](../../reviews/sub-word-level-lip-reading-with-visual-attention/)

## visual-keyword-spotting

- Table: [`visual-keyword-spotting.csv`](visual-keyword-spotting.csv) (7345 slot-filled, 18 pattern match, usual design in 12, 4 read in full)
- Inclusion rule: Studies whose ledger names a camera modality and keyword spotting, wake words or hotwords; the design compared is how the keyword is specified and which signal is used: a fixed wake word or keyword set, a text or phoneme query (zero-shot), an enrolled example query (few-shot), audio-visual fusion or visual-only input. Boundary: a study counts under every design its full text (reference list removed) names (upper bound); audio-only KWS and visual forced alignment without spotting are pattern hits only; versions count once.
- Used in: [LipLearner: Customizable Silent Speech Interactions on Mobile Devices](../../reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices/)

## visual-speech-optical-flow-input

- Table: [`visual-speech-optical-flow-input.csv`](visual-speech-optical-flow-input.csv) (7345 slot-filled, 1178 pattern match, usual design in 163, 7 read in full)
- Inclusion rule: Decoders of the shared population (lip-reading, VSR and AVSR, 610 unique) classified by whether their full text names optical flow; every prior and [concurrent] hit read and classified as optical flow used as (part of) the visual input or as a mention only. Boundary: the population is not restricted to LRW because the claim tested is stated for visual lipreading in general; flow-like learned deformation fields count only if the paper calls them optical flow; reference lists removed.
- Used in: [Deformation Flow Based Two-Stream Network for Lip Reading](../../reviews/deformation-flow-based-two-stream-network-for-lip-reading/), [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../../reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/)

## visual-speech-unit-representation-analysis

- Table: [`visual-speech-unit-representation-analysis.csv`](visual-speech-unit-representation-analysis.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Visual or audio-visual speech recognisers (lip reading, visual and audio-visual speech recognition, cued speech; any year) whose paper analyses the trained model's learned representations against speech units (phones, visemes, consonant classes, word-model states): unit-labelled projection or clustering, a cluster or separability score, probing classifiers, or layer-wise comparison. Boundary: projections labelled by speaker, emotion, modality, data source or authenticity; synthesis, separation, voice-activity and deepfake models; viseme clustering of hand-crafted features without a trained model; dimensionality reduction used as a feature step; terms in reference lists; versions of one study count once.
- Used in: [Interpreting the Role of Visemes in Audio-Visual Speech Recognition](../../reviews/interpreting-the-role-of-visemes-in-audio-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer (u-HuBERT) | 2022 |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| UniCUE: Unified Recognition and Generation Framework for Chinese Cued Speech Video-to-Speech Generation |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition |  |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines | 2015 |  |
| Consonant Classification in Mandarin Based on the Depth Image Feature: A Pilot Study | 2019 |  |
| Building large-vocabulary speaker-independent lipreading systems | 2018 |  |
| Building Large-Vocabulary Speaker-Independent Lipreading Systems |  |  |
| Building Large-vocabulary Speaker-independent Lipreading Systems | 2018 |  |
| The role of audio-visual integration in the time course of phonetic encoding in self-supervised speech models | 2025 |  |

## wearable-silent-sentence-decoding

- Table: [`wearable-silent-sentence-decoding.csv`](wearable-silent-sentence-decoding.csv) (7345 slot-filled, 54 pattern match, usual design in 30, 6 read in full)
- Inclusion rule: Sentence or phrase recognition from silently articulated speech measured by body-worn or contact non-video sensors (EMG, inertial, strain, triboelectric, magnetic, EMA, ultrasound, active acoustic); the design compared is how a sentence is decoded: whole-sentence classification, HMM decoding, CTC, or attention sequence-to-sequence. Boundary: lip video, imagined speech, overt-only and synthesis-only studies are outside; a study counts under every decoder its full text names (upper bound, related-work mentions included); versions count once.
- Used in: [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../../reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/), [Development of sEMG sensors and algorithms for silent speech recognition](../../reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition/), [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../../reviews/silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/)

## whisper-conversion-f0-and-voicing

- Table: [`whisper-conversion-f0-and-voicing.csv`](whisper-conversion-f0-and-voicing.csv) (7345 slot-filled, 79 pattern match, usual design in 4, 5 read in full)
- Inclusion rule: Systems that generate audible speech from unvoiced or silent speech signals: non-audible murmur, whispered or other unvoiced body-conducted speech, or articulatory measurements (ultrasound, lip or face video or motion capture, EMA, EMG, neural recordings), by frame mapping or by recognition followed by synthesis. Excluded: recognizers and speaker-identification systems without speech output, input that carries an artificial voiced source (electrolarynx, small sound-source devices), enhancement of noisy voiced speech, talking-head synthesis, acoustic-to-articulatory inversion, analyses, corpora and reviews. Versions merged by title. Dated against the target's first public month 2008-09 (Interspeech 2008 version): prior = first public before 2008-03, [concurrent] = 2008-03 to 2009-03, [later] after; the authors' own Speech Prosody paper (2008-05) is [concurrent] and is not counted as prior. Design compared: how the converter obtains F0 and voicing of the output (predicted from the input by one joint model or by a separate voicing classifier and F0 regressor; not predicted; supplied as input) and the input time span used for F0. Boundary: whisper output needs no F0 and is counted as no prediction.
- Used in: [Improvement to a NAM-captured whisper-to-speech system](../../reviews/improvement-to-a-nam-captured-whisper-to-speech-system/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Acoustic Compensation Method for Accepting Different Recording Devices in Body-Conducted Voice Conversion | 2010 |  |
| Whispered-to-voiced Alaryngeal Speech Conversion with Generative Adversarial Networks |  |  |
| End-to-End Whisper to Natural Speech Conversion using Modified Transformer Network |  |  |
| Attention-Guided Generative Adversarial Network for Whisper to Normal Speech Conversion (AGAN-W2SC) |  |  |
| Generative Models for Improved Naturalness, Intelligibility, and Voicing of Whispered Speech |  |  |
| WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions |  |  |
| Vocoder-Free Non-Parallel Conversion of Whispered Speech With Masked Cycle-Consistent Generative Adversarial Networks |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| MaskCycleGAN-based Whisper to Normal Speech Conversion | 2024 |  |
| Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset | 2025 |  |
| WhisperVC: Decoupled Cross-Domain Alignment and Speech Generation for Low-Resource Whisper-to-Normal Conversion |  |  |
| FlowW2N: Whispered-to-Normal Speech Conversion via Flow-Matching | 2026 |  |
| WhispEar: A Bi-directional Framework for Scaling Whispered Speech Conversion via Pseudo-Parallel Whisper Generation | 2026 |  |
| Voice conversion for various types of body transmitted speech | 2009 |  |
| Voice conversion for enhancing various types of body-conducted speech detected with non-audible murmur microphone | 2010 |  |
| doi-10.1145-3544548.3580706 |  |  |
| Conversion of body conducted unvoiced speech (murmur) to normal speech using hidden Markov model (HMM) | 2018 |  |
| Integrating Gray Wolf Optimization with Deep Learning for Enhancing NAM-to-Speech Conversion | 2024 |  |
| Technologies for Processing Body-Conducted Speech Detected with Non-Audible Murmur Microphone | 2009 |  |
| Multimodal HMM-based speech-to-speech conversion system for silent speech interfaces | 2009 |  |
| Non-audible murmur enhancement based on statistical conversion using air- and body-conductive microphones in noisy environments | 2015 |  |
| Predicting F0 and voicing from NAM-captured whispered speech | 2008 |  |
| VocalHUM: real-time whisper-to-speech enhancement for patients with vocal frailty | 2023 |  |
| Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion | 2022 |  |
| Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion |  |  |
| Improvement Speaker Similarity for Zero-Shot Any-to-Any Voice Conversion of Whispered and Regular Speech |  |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs | 2018 |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs |  |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement based on Real-Time Statistical Voice Conversion |  |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion | 2018 |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models | 2025 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models |  |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones in Noisy Environments |  |  |
| Technologies for Processing Body-Conducted Speech Detected with Non-Audible Murmur Microphone | 2009 |  |
| Improving Intelligibility of Enhanced Non-Audible Murmur Speech in Noisy Environments | 2015 |  |
| Improving intelligibility of Nonaudible Murmur Enhancement in Noisy Environments / 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |
| Real-time statistical voice conversion implementation on DSP | 2013 |  |
| Silent Communication: whispered speech-to-clear speech conversion | 2010 |  |
| Acoustic compensation method for accepting different recording devices in body-conducted voice conversion | 2010 |  |
| Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database | 1998 |  |
| Articulatory synthesis using corpus-based estimation of line spectrum pairs | 2005 |  |
| NAM-to-Speech Conversion with Gaussian Mixture Models | 2005 |  |
| Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion | 2006 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| Speech synthesis from real time ultrasound images of the tongue | 2004 |  |
| Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model | 2008 |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |

## whisper-conversion-intermediate-representation

- Table: [`whisper-conversion-intermediate-representation.csv`](whisper-conversion-intermediate-representation.csv) (7345 slot-filled, 60 pattern match, usual design in 50, 5 read in full)
- Inclusion rule: Same population as M02/whisper-to-normal-training-pairing (unvoiced or whispered acoustic or body-conducted speech converted to voiced speech audio); classify the intermediate representation the converter maps through: frame-level spectral features (MCEP, mel spectrogram, GMM/DNN mapping), self-supervised speech units or features (HuBERT, wav2vec, ContentVec), or an ASR-to-TTS text cascade. Boundary: an SSL model used only for evaluation does not count; recognition-only and normal-to-whisper studies are excluded; count versions once.
- Used in: [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../../reviews/wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/)

## within-word-phoneme-onset-classification

- Table: [`within-word-phoneme-onset-classification.csv`](within-word-phoneme-onset-classification.csv) (7345 slot-filled, 51 pattern match, usual design in 27, 5 read in full)
- Inclusion rule: Studies in the wiki first public before 2013-11 (ledger year, else manifest date; every 2013 item checked by month, one with an unresolved month excluded) whose full text names an intracranial recording (ECoG, intracortical, sEEG, Utah or microelectrode array, single units, depth electrodes) and a speech unit (phoneme, vowel, consonant, syllable); the design of interest is whether analysis windows are aligned to the onset of each phoneme inside a produced word (phoneme events within words) or to the trial cue, stimulus or word or speech onset. Boundary: perception, review and mapping papers stay in the population (upper bound); versions merged by title; target and its duplicate folder excluded;
- Used in: [Direct classification of all American English phonemes using signals from functional speech motor cortex](../../reviews/direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co/)

## word-lipreading-back-end-dilation-design

- Table: [`word-lipreading-back-end-dilation-design.csv`](word-lipreading-back-end-dilation-design.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Lip-reading decoders whose text or component records mention LRW or LRW-1000 / CAS-VSR-W1K (a mention filter; some report results only on other data) in the shared lip-reading population (decoders named in title or component records; surveys, datasets, perception, synthesis and other non-decoder titles removed; versions merged by real title; target excluded), dated against the target's first public month 2025-06: prior before 2024-12, [concurrent] 2024-12 to 2025-12, [later] after; plus the four LRW decoders the target cites that are outside the collection. Classified by temporal back end: MS-TCN or DC-TCN used as the system's own back end (every multi-scale-TCN and dense-TCN keyword hit classified at the matching passage as used or mentioned), and by dilation design: one dilation per layer versus a separate dilation for each skip-connected input (every dilation keyword hit classified; per-input dilation terms also run over the whole collection). Boundary: a study that only compares or cites a back end is not a user; generic TCN hits outside the MS-TCN / DC-TCN family are not classified, so the 13 users are a lower bound for temporal-convolution back ends.
- Used in: [TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading](../../reviews/td3net-a-temporal-densely-connected-multi-dilated-convolutional-network-for-lipreading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip Reading Sentences in the Wild |  |  |
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| Deep word embeddings for visual speech recognition |  |  |
| End-to-End Audiovisual Speech Recognition |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild |  |  |
| Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| On the Importance of Video Action Recognition for Visual Lipreading |  |  |
| Learning from Videos with Deep Convolutional LSTM Networks |  |  |
| Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading |  |  |
| MobiVSR: A Visual Speech Recognition Solution for Mobile Devices |  |  |
| Multi-Grained Spatio-temporal Modeling for Lip-reading |  |  |
| Towards Pose-invariant Lip-Reading |  |  |
| Lipreading using Temporal Convolutional Networks |  |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recogn |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| Deformation Flow Based Two-Stream Network for Lip Reading |  |  |
| Mutual Information Maximization for Effective Lip Reading |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading |  |  |
| "Notic My Speech" -- Blending Speech Patterns With Multimedia |  |  |
| Towards Practical Lipreading with Distilled and Efficient Models |  |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks |  |  |
| Learn an Effective Lip Reading Model without Pains |  |  |
| Lip-reading with Hierarchical Pyramidal Convolution and Self-Attention |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers |  |  |
| Contrastive Learning of Global-Local Video Representations |  |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision |  |  |
| Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading |  |  |
| Personalized One-Shot Lipreading for an ALS Patient |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recogniti |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognitio |  |  |
| Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Vid |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillatio |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Training Strategies for Improved Lip-reading |  |  |
| Audio-visual video face hallucination with frequency supervision and cross modality suppor |  |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition |  |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling an |  |  |
| Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels |  |  |
| Multi-Temporal Lip-Audio Memory for Visual Speech Recognition |  |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-trai |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibi |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Liprea |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token S |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| RAL: Redundancy-Aware Lipreading Model Based on Differential Learning with Symmetric Views |  |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading |  |  |
| Discriminative Multi-modality Speech Recognition |  |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading |  |  |
| Lip Reading in the Wild |  |  |
| Text Extraction and Translation Through Lip Reading using Deep Learning |  |  |
| Lip2Text: Sentence-Level Lipreading on English Speakers Using the Deep Learning Approach |  |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions |  |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading |  |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Ac |  |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices |  |  |
| Robust Face Frontalization For Visual Speech Recognition |  |  |
| Using Lip Reading Recognition to Predict Daily Mandarin Conversation |  |  |
| Another Point of View on Visual Speech Recognition |  |  |
| Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image |  |  |
| Improving computer lipreading via DNN sequence discriminative training techniques |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party |  |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms |  |  |
| Lip Reading with Hahn Convolutional Neural Networks |  |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition |  |  |
| Lightweight Operations for Visual Speech Recognition |  |  |
| SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer |  |  |
| Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign La |  |  |
| Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconst |  |  |
| InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech |  |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resour |  |  |
| End-to-End Audio-Visual Learning for Cochlear Implant Sound Coding Simulations in Noisy En |  |  |
| Designing Practical Models for Isolated Word Visual Speech Recognition |  |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using |  |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition |  |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series |  |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin T |  |  |
| Analysis of Lip Reading of Assamese Digits using Deep Learning |  |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation |  |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers |  |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading |  |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Le |  |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading |  |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results |  |  |
| DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CT |  |  |

## word-lipreading-self-attention-with-tcn-back-end

- Table: [`word-lipreading-self-attention-with-tcn-back-end.csv`](word-lipreading-self-attention-with-tcn-back-end.csv) (7345 slot-filled, 161 pattern match, usual design in 122, 10 read in full)
- Inclusion rule: Lip-reading decoders whose main text names LRW, LRW-1000 or CAS-VSR-W1K, merged by real title, plus every word-level decoder the target cites (sentence-level and audio-visual studies that name these benchmarks stay in); each is labelled by whether self-attention layers are combined with a temporal-convolution back end, and where: before the TCN on the visual stream (the target's design; a Transformer combined with a TCN in unstated order counts here), on an auxiliary stream before the TCN, or after the TCN. Boundary: related-work mentions, comparison-table rows, separate Transformer or TCN back ends compared one at a time, squeeze-and-excitation channel attention, spatial window attention in the front end and attention-weighted pooling count as no combination; dataset papers, keyword spotting, synthesis and surveys are excluded; dated against 2025-08 (prior before 2025-02, [concurrent] 2025-02 to 2026-02, [later] after).
- Used in: [InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition](../../reviews/infosyncnet-information-synchronization-temporal-convolutional-network-for-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Lightweight Operations for Visual Speech Recognition |  |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adapta |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnost |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Development and evaluation of a deep learning algorithm for German word recognition from l |  |  |
| SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer |  |  |
| Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign La |  |  |
| TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading |  |  |
| Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconst |  |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resour |  |  |
| End-to-End Audio-Visual Learning for Cochlear Implant Sound Coding Simulations in Noisy En |  |  |
| Designing Practical Models for Isolated Word Visual Speech Recognition |  |  |
| GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition |  |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Spee |  |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Le |  |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation |  |  |
| Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environme |  |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information |  |  |
| A multistream attention based neural network for visual speech recognition and sign langua |  |  |
| Lip reading systems for Urdu alphabets in diverse environments |  |  |
| E-commerce video & content understanding via vision: a comprehensive study on lip reading |  |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning |  |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results |  |  |
| Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures |  |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using |  |  |
| Automatic lipreading using convolutional neural networks and orthogonal moments |  |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series |  |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin T |  |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Ass |  |  |
| DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CT |  |  |
| LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning |  |  |
| Analysis of Lip Reading of Assamese Digits using Deep Learning |  |  |
| Development and Evaluation of a 2D Convolutional Neural Network with Temporal Shift Module |  |  |
| Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Lo |  |  |
| Lip Reading Sentences in the Wild |  |  |
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| Combining Multiple Views for Visual Speech Recognition |  |  |
| Deep word embeddings for visual speech recognition |  |  |
| End-to-End Audiovisual Speech Recognition |  |  |
| LCANet: End-to-End Lipreading with Cascaded Attention-CTC |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| On the Importance of Video Action Recognition for Visual Lipreading |  |  |
| Learning from Videos with Deep Convolutional LSTM Networks |  |  |
| Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading |  |  |
| MobiVSR: A Visual Speech Recognition Solution for Mobile Devices |  |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| Multi-Grained Spatio-temporal Modeling for Lip-reading |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| Towards Pose-invariant Lip-Reading |  |  |
| Lipreading using Temporal Convolutional Networks |  |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recogn |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| Deformation Flow Based Two-Stream Network for Lip Reading |  |  |
| Mutual Information Maximization for Effective Lip Reading |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading |  |  |
| "Notic My Speech" -- Blending Speech Patterns With Multimedia |  |  |
| Towards Practical Lipreading with Distilled and Efficient Models |  |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks |  |  |
| Learn an Effective Lip Reading Model without Pains |  |  |
| Lip-reading with Hierarchical Pyramidal Convolution and Self-Attention |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers |  |  |
| Lip reading using external viseme decoding |  |  |
| Contrastive Learning of Global-Local Video Representations |  |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision |  |  |
| Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading |  |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels |  |  |
| Sub-word Level Lip Reading With Visual Attention |  |  |
| Personalized One-Shot Lipreading for an ALS Patient |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recogniti |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognitio |  |  |
| Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Vid |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillatio |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Training Strategies for Improved Lip-reading |  |  |
| Relaxed Attention for Transformer Models |  |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representa |  |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition |  |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers |  |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling an |  |  |
| SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision |  |  |
| Multi-Temporal Lip-Audio Memory for Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge |  |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-trai |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels f |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibi |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Do VSR Models Generalize Beyond LRS3? |  |  |
| Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Liprea |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-V |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token S |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language |  |  |
| RAL: Redundancy-Aware Lipreading Model Based on Differential Learning with Symmetric Views |  |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition |  |  |
| Neuromorphic Lip-reading with signed spiking gated recurrent units |  |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading |  |  |
| Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading |  |  |
| Discriminative Multi-modality Speech Recognition |  |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading |  |  |
| 3D Convolutional Neural Networks for Cross Audio-Visual Matching Recognition |  |  |
| Lip Reading Sentences Using Deep Learning With Only Visual Cues |  |  |
| Visual Speech-Aware Perceptual 3D Facial Expression Reconstruction from Videos (SPECTRE) |  |  |
| Text Extraction and Translation Through Lip Reading using Deep Learning |  |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits |  |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Ne |  |  |
| Visual Speech Recognition using VGG16 Convolutional Neural Network |  |  |
| Lip reading of Sentence with combined model of long short-term memory network and temporal |  |  |
| Lip2Text: Sentence-Level Lipreading on English Speakers Using the Deep Learning Approach |  |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition |  |  |
| Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network |  |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features |  |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial I |  |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions |  |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading |  |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognitio |  |  |
| Future Speech Interfaces with Sensors and Machine Intelligence |  |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Ac |  |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices |  |  |
| A Novel Task-Oriented Approach Toward Automated Lip-Reading System Implementation |  |  |
| Korean Lip-Reading: Data Construction and Sentence-Level Lip-Reading |  |  |
| Robust Face Frontalization For Visual Speech Recognition |  |  |
| End-to-end Neuromorphic Lip Reading |  |  |
| Using Lip Reading Recognition to Predict Daily Mandarin Conversation |  |  |
| Lip reading using deep learning in Turkish language |  |  |
| Another Point of View on Visual Speech Recognition |  |  |
| Visual Speech for Obstructive Sleep Apnea Detection |  |  |
| MobiLipNet: Resource-efﬁcient deep learning based lipreading |  |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party |  |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Improved Automatic Lip-Reading Based on the Evaluation of Intensity Level of Speaker’s Emo |  |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms |  |  |
| Lip Reading in the Wild |  |  |
| Lip Reading Using Convolutional Neural Networks with and without Data Augmentation |  |  |
| Lip Reading with Hahn Convolutional Neural Networks |  |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation |  |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual |  |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers |  |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on |  |  |
| AVSRBench: A Multi-Condition AVSR Benchmark |  |  |
| Accurate and Resource-Efficient Lipreading with EfficientNetV2 and Transformers |  |  |
| Audio-visual speech recognition in-the-wild: multi-angle vehicle cabin corpus and attention-based method |  |  |
| Improved word-level lipreading with temporal shrinkage network and NetVLAD |  |  |
| Lipreading model based on whole-part collaborative learning |  |  |
| GSLip: a global lip-reading framework with solid dilated convolutions |  |  |
| Audio-visual speech recognition based on regulated transformer and spatio-temporal fusion strategy for driver assistive systems |  |  |

## word-lipreading-temporal-backend

- Table: [`word-lipreading-temporal-backend.csv`](word-lipreading-temporal-backend.csv) (7345 slot-filled, 156 pattern match, usual design in 115, 6 read in full)
- Inclusion rule: Studies whose ledger names the English LRW benchmark or the Mandarin LRW-1000 / CAS-VSR-W1K benchmark (word-level lip reading), classified by the temporal back end their full text names: recurrent (LSTM or GRU), temporal convolution (TCN, MS-TCN, DC-TCN or a temporal-convolution back end), Transformer, Conformer. Boundary: a study counts under every design its text names, related-work mentions included (upper bound); audio-visual studies stay in; versions count once by key; dated split by first public month (prior before 2019-07, [concurrent] 2019-07 to 2020-07, [later] after).
- Used in: [Combining Residual Networks with LSTMs for Lipreading](../../reviews/combining-residual-networks-with-lstms-for-lipreading/), [Learn an Effective Lip Reading Model without Pains](../../reviews/learn-an-effective-lip-reading-model-without-pains/), [Lip-reading with Densely Connected Temporal Convolutional Networks](../../reviews/lip-reading-with-densely-connected-temporal-convolutional-networks/), [Lipreading using Temporal Convolutional Networks](../../reviews/lipreading-using-temporal-convolutional-networks/), [Multi-Grained Spatio-temporal Modeling for Lip-reading](../../reviews/multi-grained-spatio-temporal-modeling-for-lip-reading/), [Training Strategies for Improved Lip-reading](../../reviews/training-strategies-for-improved-lip-reading/)

## word-lipreading-temporal-frame-weighting

- Table: [`word-lipreading-temporal-frame-weighting.csv`](word-lipreading-temporal-frame-weighting.csv) (7345 slot-filled, 156 pattern match, usual design in 13, 5 read in full)
- Inclusion rule: The LRW / LRW-1000 subset of the shared population (99 unique, dated against 2020-03), classified by whether the full text names temporal attention, attention pooling, frame weighting, key frames or self-attention, and on reading of the prior and [concurrent] hits by whether the decoder learns weights over time steps or only mentions it. Boundary: attention decoders of sentence-level models count as used when the decoder is evaluated on LRW; mentions in related work count as mention only; versions merged; target excluded.
- Used in: [Mutual Information Maximization for Effective Lip Reading](../../reviews/mutual-information-maximization-for-effective-lip-reading/)

## word-lipreading-visual-front-end-pre-lrw

- Table: [`word-lipreading-visual-front-end-pre-lrw.csv`](word-lipreading-visual-front-end-pre-lrw.csv) (7345 slot-filled, 371 pattern match, usual design in 101, 6 read in full)
- Inclusion rule: Machine lip-reading recognizers (visual-only or audio-visual) that recognise words, phrases, letters, digits, phones or sentences from lip or face video and report a recognition result, first public up to May 2017, merged by real title, plus every lip-reading corpus or decoder the target cites. Candidates: records with a camera modality whose title or component text names lip reading, speechreading, visual or audio-visual speech recognition, visemes, or a lip-reading corpus (OuluVS, AVLetters, CUAVE, GRID, LRW). Boundary: human speechreading and perception studies, neuroscience, synthesis and animation, enhancement and separation, voice-activity and prominence detection, lip tracking, tongue or ultrasound sensing and surveys are excluded; works with no source text are decided on the target's description. Classified by the visual front end: hand-crafted features (DCT, PCA or appearance models, lip contours, LBP-TOP and similar) with an HMM, SVM or template classifier, versus a deep network on mouth pixels or features (CNN, deep autoencoder or belief network, deep bottleneck features, LSTM). Keyword matches for deep networks include mentions and are an upper bound.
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

## word-lipreading-visual-frontend

- Table: [`word-lipreading-visual-frontend.csv`](word-lipreading-visual-frontend.csv) (7345 slot-filled, 156 pattern match, usual design in 106, 6 read in full)
- Inclusion rule: Studies whose ledger names the English LRW benchmark or the Mandarin LRW-1000 / CAS-VSR-W1K benchmark (word-level lip reading), classified by the visual front end their full text names: spatiotemporal (3D) convolution, ResNet trunk, VGG trunk, ViT or patch transformer. Boundary: a study counts under every design its text names, related-work mentions included (upper bound); audio-visual studies stay in; versions count once by ledger key (the target has three keys); dated by first public month (prior before 2016-09, [concurrent] 2016-09 to 2017-09, [later] after).
- Used in: [Combining Residual Networks with LSTMs for Lipreading](../../reviews/combining-residual-networks-with-lstms-for-lipreading/), [Discriminative Multi-modality Speech Recognition](../../reviews/discriminative-multi-modality-speech-recognition/), [Learn an Effective Lip Reading Model without Pains](../../reviews/learn-an-effective-lip-reading-model-without-pains/), [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../../reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/), [Multi-Grained Spatio-temporal Modeling for Lip-reading](../../reviews/multi-grained-spatio-temporal-modeling-for-lip-reading/)

## word-lipreading-window-attention-visual-encoder

- Table: [`word-lipreading-window-attention-visual-encoder.csv`](word-lipreading-window-attention-visual-encoder.csv) (7345 slot-filled, 249 pattern match, usual design in 41, 6 read in full)
- Inclusion rule: Word-level lip-reading decoders (visual-only or audio-visual) reporting top-1 accuracy on English LRW or on Mandarin LRW-1000 (CAS-VSR-W1K), merged by real title, plus every decoder the target cites; candidates are the records whose title or component text names LRW, lip reading in the wild, LRW-1000 or CAS-VSR-W1K, the main-text LRW matches of the earlier word-level population, and the target reference list. Boundary: sentence-level systems that use LRW only for pre-training, keyword spotting, synthesis, enhancement, forgery detection, other-language corpora, datasets without a decoder and surveys are excluded; works with no source text are decided on the citing paper's description. Classified by the visual front end: 3D convolution with a ResNet trunk, other CNN front ends, a transformer front end, and specifically windowed (Swin-type) self-attention over image patches; related-work mentions of vision transformers do not count as a design (2 prior keyword hits, both mentions).
- Used in: [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../../reviews/a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/), [DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss](../../reviews/deeplip-a-hybrid-cnn-rnn-lstm-framework-for-end-to-end-visual-speech-recognition-using-ctc-loss/), [Dual-Stream Former: A Dual-Branch Transformer Architecture for Visual Speech Recognition](../../reviews/dual-stream-former-a-dual-branch-transformer-architecture-for-visual-speech-recognition/), [SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer](../../reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer/)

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
| LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition |  |  |
| Accurate and resource-efficient lipreading with EfficientNetV2 and Transformers (Koumparoulis and Potamianos, ICASSP 2022) |  |  |
| A lip reading method based on 3D convolutional vision transformer (Wang, Pu and Chen, IEEE Access 2022) |  |  |
| Lipreading model based on whole-part collaborative learning (Tian et al., ICASSP 2022) |  |  |
| CroMM-VSR: Cross-modal memory augmented visual speech recognition (Kim et al., IEEE TMM 2021) |  |  |
