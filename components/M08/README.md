# M08 Output

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## articulatory-f0-prediction

- Table: [`articulatory-f0-prediction.csv`](articulatory-f0-prediction.csv) (3268 slot-filled, 138 pattern match, usual design in 31, 5 read in full)
- Inclusion rule: Include studies that generate speech (waveform or vocoder features) from a non-acoustic speech signal (ultrasound, EMA, PMA, EMG, lip or face video, rtMRI, intracranial or scalp neural recordings) and in which F0 or voicing of the output is predicted or evaluated. Boundary: exclude acoustic-input conversion (whisper, electrolarynx or NAM as the only input), talking-head or head-motion synthesis driven by speech, text-to-speech after text decoding, and reviews; the pattern match is an upper bound; versions count once by key.
- Used in: [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../../reviews/a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/), [Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks](../../reviews/articulatory-to-acoustic-conversion-with-cascaded-prediction-of-spectral-and-excitation-features-usi/), [Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces](../../reviews/autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces/), [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../../reviews/direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/), [F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces](../../reviews/f0-estimation-for-dnn-based-ultrasound-silent-speech-interfaces/), [Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder](../../reviews/ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder/), [Whispered-to-voiced Alaryngeal Speech Conversion with Generative Adversarial Networks](../../reviews/whispered-to-voiced-alaryngeal-speech-conversion-with-generative-adversarial-networks/)

## audio-visual-speech-translation-output

- Table: [`audio-visual-speech-translation-output.csv`](audio-visual-speech-translation-output.csv) (3268 slot-filled, 1049 pattern match, usual design in 552, 3 read in full)
- Inclusion rule: VSR/AVSR studies (lip-reading, visual or audio-visual speech recognition pattern in the ledger; 1,049 unique) whose full text names speech-to-text translation output (speech translation, AVST, VST) or BLEU; among prior and [concurrent] hits, classified on reading into systems that output a translation from lip or audio-visual input versus BLEU used as a transcription metric or named in related work. Boundary: speech-to-speech translation and sign-language translation are out; versions count once by key; target excluded.
- Used in: [MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition](../../reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation/), [Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing](../../reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p/), [Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation](../../reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr/)

## bangla-lip-reading-output-space

- Table: [`bangla-lip-reading-output-space.csv`](bangla-lip-reading-output-space.csv) (3268 slot-filled, 5 pattern match, usual design in 7, 2 read in full)
- Inclusion rule: Bangla or Bengali visual speech decoders (video or lip-image input, any output) first public before 2026-04, from the whole collection plus every work the target cites; classified by output space: a label from a closed list against a generated character or sub-character string. Boundary: dataset deposits with no system, studies without a Bengali result, reviews, audio-only and sign-language systems excluded; versions merged by title. Online theses within the target own search scope (Sec. 2.2) are included.
- Used in: [The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results](../../reviews/the-first-character-level-visual-speech-recognition-for-bangla-task-protocol-and-results/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures | 2025 |  |
| LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures | 2024 |  |
| BenAV: A Bengali audio-visual corpus for visual speech recognition | 2021 |  |
| Lip reading Bengali words | 2022 |  |
| Deep learning and ensemble machine learning for Bengali vowel recognition from consonant pronunciation using face and lip images | 2023 |  |
| Bengali word detection from lip movements using Mask RCNN and generalized linear model | 2024 |  |
| Lip landmark aided Bengali visual speech recognition leveraging Xception and Multi-GRU architecture | 2025 |  |
| Transformer-Driven Multimodal Visual Speech Recognition of Bengali Numerals | 2025 |  |
| Silent voice: harnessing deep learning for lip-reading in Bangla | 2024 |  |

## biosignal-to-speech-voice-control

- Table: [`biosignal-to-speech-voice-control.csv`](biosignal-to-speech-voice-control.csv) (3268 slot-filled, 93 pattern match, usual design in 48, 4 read in full)
- Inclusion rule: Include studies that synthesize speech audio from a non-acoustic speech signal (surface EMG, mouth or face video, ultrasound, articulography, neural recordings) and set the output voice through a speaker representation, whether taken from reference audio, a speaker label or a face image. Boundary: exclude single-voice systems that only reproduce the recorded speaker, text-to-speech after text decoding, and conversion from acoustic input (whisper, NAM); count versions of one study once.
- Used in: [DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets](../../reviews/diffmv-ets-diffusion-based-multi-voice-electromyography-to-speech-conversion-using-speaker-independe/), [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../../reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/), [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../../reviews/personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/), [Speaker disentanglement in video-to-speech conversion](../../reviews/speaker-disentanglement-in-video-to-speech-conversion/), [Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only](../../reviews/speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild | 2022 | Sec. 3.2.4 |

## brain-text-output-vocabulary

- Table: [`brain-text-output-vocabulary.csv`](brain-text-output-vocabulary.csv) (3268 slot-filled, 688 pattern match, usual design in 10, 8 read in full)
- Inclusion rule: Brain-signal studies (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical) whose ledger text names language or text decoding. Included: a decoder whose output is multi-word language (closed-set sentence, phrase or passage identity, or a phone, character, word or token sequence), whether the language was read, heard, produced, attempted or imagined. Excluded: isolated-unit decoders (phonemes, vowels, characters, single words or commands), acoustic reconstruction, selection-based spelling (P300, SSVEP, cursor), attention or perception studies without a language decoder, reviews, datasets, non-brain signals. Versions and further reports of one study merged. Design compared: the output set the decoder emits (closed utterance set, phones, words from a training lexicon, characters, pretrained-LM subword tokens) and whether it can emit words absent from training. prior = first public before 2021-06; [concurrent] 2021-06 to 2022-06 (target first public 2021-12, arXiv); [later] after 2022-06.
- Used in: [Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification](../../reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification/)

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

## content-and-identity-output

- Table: [`content-and-identity-output.csv`](content-and-identity-output.csv) (3268 slot-filled, 75 pattern match, usual design in 67, 4 read in full)
- Inclusion rule: Same verification population as the M03 topic; the design compared is what the deployed system returns: an identity decision only, or decoded content (word, digit, password, command) together with an identity decision from the same utterance; also whether silent or unvoiced input, EER and attack or liveness tests are named. Boundary: content and identity produced by separately trained stages still count as joint output; a study counts under every design its full text names.
- Used in: [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../../reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/)

## handwriting-bci-text-output

- Table: [`handwriting-bci-text-output.csv`](handwriting-bci-text-output.csv) (3268 slot-filled, 32 pattern match, usual design in 2, 3 read in full)
- Inclusion rule: Decoders that turn recorded neural activity (any signal: intracortical, ECoG, EEG) during attempted or imagined handwriting into characters, text or pen trajectories, first public before 2024-01 (target first public 2024-07 as a medRxiv preprint: prior before 2024-01, [concurrent] 2024-01 to 2025-01, [later] after 2025-01). Reviews, surveys, typing and speech decoders and non-neural work are excluded; versions of one study count once. Design compared: how text is produced: a classifier over a trained character set, or decoded trajectories recognised as text (generic handwriting recogniser or template matching over a character library), and whether the test characters were absent from decoder training.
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

## heard-sound-category-decoder-class-set

- Table: [`heard-sound-category-decoder-class-set.csv`](heard-sound-category-decoder-class-set.csv) (3268 slot-filled, 111 pattern match, usual design in 7, 4 read in full)
- Inclusion rule: Decoders whose classes are categories of a heard sound (speech in different languages or intelligibility, music, silence or rest, or other sound categories), from brain or head signals with any sensor, reporting a classification result. Prior: first public before 2026-03-08 (six months before the target's first public date, 2026-09-08); 2026-03-08 to 2027-03-08 is [concurrent]. Versions and reports of the same study once. Boundary: produced, attempted or imagined speech, words, phonemes, tones or phonetic contrasts as classes, encoding or tracking analyses without a category classifier, animal recordings, reviews and datasets without their own decoder, and sensors on the face, mouth or tongue are excluded. Design compared: sensor family (contact, scanner, implanted, remote) and number of classes; for M12 also the order of classes within a run and the test session.
- Used in: [Non-contact optical decoding of multiple cortical language and auditory response states in Wernicke's area](../../reviews/non-contact-optical-decoding-of-multiple-cortical-language-and-auditory-response-states-in-werni/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| Contactless optical decoding of cortical language responses via region-transferable speckle dynamics | 2026 |  |
| Similar Hierarchical Representation of Speech and Other Complex Sounds In the Brain and Deep Residual Networks: An MEG Study | 2023 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Decoding Multiple Sound-Categories in the Auditory Cortex by Neural Networks: An fNIRS Study | 2021 |  |
| The Temporal Voice Areas are not | 2022 |  |
| Distinct functional levels of human voice processing in the auditory cortex | 2023 |  |

## imagined-speech-eeg-generated-text-output

- Table: [`imagined-speech-eeg-generated-text-output.csv`](imagined-speech-eeg-generated-text-output.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Population: scalp-EEG decoders of imagined, inner, covert or silent speech (any output; EEG alone or fused with EMG or fMRI), merged by title into studies; reviews, data descriptors without a decoder, neural analyses without a decoder, speaker identification and intracranial recordings excluded; versions once. Design compared: the use-time output: class labels from a closed set, audio or voice, sentence text from a closed sentence set, or free text generated by a language model for sentences. Boundary: a sentence decoder tested only on sentences repeated in training counts as closed-set sentence text; non-EEG signals (fMRI, fNIRS, MEG) are outside the population and recorded separately.
- Used in: [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../../reviews/a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The Performance of a Lip-Sync Imagery Model... (Naebi & Feng) | 2023 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI | 2024 |  |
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
| EEG Classification of Covert Speech Using Regularized Neural Networks | 2017 |  |

## intracranial-imagined-speech-output-unit

- Table: [`intracranial-imagined-speech-output-unit.csv`](intracranial-imagined-speech-output-unit.csv) (3268 slot-filled, 89 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Same intracranial imagined-speech decoder population. Design of interest: the decoded output unit of imagined trials: task versus rest, phoneme or vowel class, consonant class, whole-word identity, continuous acoustic features, sentence text. Boundary: word stimuli whose sub-word units are classified (Pei 2011) count as sub-word output. Population: human intracranial (ECoG, sEEG, depth, intracortical) decoders of imagined, covert or inner speech; excluded are attempted speech decoded from unit firing (Guenther 2009, Brumberg 2011), scalp EEG/MEG, listening-only reconstruction, overt-only studies, analyses without a decoder and reviews; versions count once. Priors: first public before 2015-11; [concurrent] 2015-11 to 2016-11. Pattern-match studies first public up to 2015 (Leuthardt 2011 undated in the ledger, resolved from its text): 8 unique; excluded listening-only (Pasley 2012, Yang 2015), no decoder (Leuthardt 2012 gamma time course), overt-only (Lotte 2015), leaving 4 decoders.
- Used in: [Word pair classification during imagined speech using direct brain recordings](../../reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings/)

## intracranial-semantic-category-decoding

- Table: [`intracranial-semantic-category-decoding.csv`](intracranial-semantic-category-decoding.csv) (3268 slot-filled, 17 pattern match, usual design in 3, 4 read in full)
- Inclusion rule: Decoders that output the semantic category, semantic class or semantic feature vector of single words or objects from human intracranial recordings (ECoG, sEEG, depth or microelectrode arrays), any task (reading, naming, listening, silent judgment, conversation). Boundary: encoding models that predict neural activity from embeddings, activation contrasts without a decoder, phonetic or word-identity classifiers, non-human recordings, reviews and datasets are excluded; versions merged by title; first-public dates from the earliest version. Design compared: whether the decoding window is locked to an external stimulus that shows or names the concept (cue present) or to self-initiated speech without such a cue.
- Used in: [Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study](../../reviews/spatiotemporal-dynamics-in-prespeech-semantic-category-decoding-an-intracranial-eeg-study/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| All spectral frequencies of neural activity reveal semantic representation in the human anterior ventral temporal cortex | 2025 |  |
| Decoding semantics from natural speech using human intracranial EEG | 2025 |  |
| Representational similarity learning reveals a graded multidimensional semantic space in the human brain | 2024 |  |
| All spectral frequencies of neural activity reveal semantic representation in the human anterior temporal lobe | 2026 |  |
| Evidence for a deep, distributed and dynamic code for animacy in human ventral anterior temporal cortex | 2021 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract concepts | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| First-Pass Selectivity for Semantic Categories in Human Anteroventral Temporal Lobe | 2011 |  |
| Decoding semantic information from human electrocorticographic (ECoG) signals | 2011 |  |
| Semantic attributes are encoded in human electrocorticographic signals during visual object recognition | 2017 |  |

## intracranial-synthesis-waveform-generation

- Table: [`intracranial-synthesis-waveform-generation.csv`](intracranial-synthesis-waveform-generation.csv) (3268 slot-filled, 180 pattern match, usual design in 51, 2 read in full)
- Inclusion rule: Include studies that reconstruct speech acoustics (spectrograms, vocoder features or waveforms) from intracranial recordings (ECoG, sEEG or depth electrodes, intracortical arrays) made during overt, mouthed, attempted or imagined speech production. Boundary: exclude reconstruction of heard speech, text-only decoding read out by a TTS engine, and reviews or citation-only mentions; count versions of one study once. The ledger pattern also admits some reviews and text-decoding papers, so its count is an upper bound. Design of interest: how predicted acoustic features become a waveform (neural vocoder such as WaveNet, WaveGlow or HiFi-GAN; Griffin-Lim or other iterative phase reconstruction; parametric vocoder; unit selection).
- Used in: [A neural speech decoding framework leveraging deep learning and speech synthesis](../../reviews/a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/), [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../../reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis/), [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../../reviews/brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/), [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../../reviews/brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/), [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../../reviews/generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/), [MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction](../../reviews/mistr-multi-modal-ieeg-to-speech-synthesis-with-transformer-based-prosody-prediction-and-neural-phas/), [Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks](../../reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks/), [Speech synthesis from intracranial stereotactic Electroencephalography using a neural vocoder](../../reviews/speech-synthesis-from-intracranial-stereotactic-electroencephalography-using-a-neural-vocoder/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 | Sec. 4 |

## isolated-word-lipreading-recognition-unit

- Table: [`isolated-word-lipreading-recognition-unit.csv`](isolated-word-lipreading-recognition-unit.csv) (3268 slot-filled, 612 pattern match, usual design in 26, 7 read in full)
- Inclusion rule: Machine lip-reading recognisers (visual-only or audio-visual) that report a recognition result from lip or face video, taken from the decided 371-candidate population of the M06 topic table word-lipreading-visual-front-end-pre-lrw (merged by real title), re-dated against the target, plus the prior recognisers found by this topic's keyword run that the table lacks (10 added) and every lip-reading decoder the target cites. Each prior recogniser gets one label for the unit its words are built from: whole-word units (one model, template, rule set or class per word, digit, letter or phrase), sub-word units (phone, viseme or articulatory-feature models joined through a lexicon), unit not stated (or no source text), or no word recogniser (viseme, vowel or shape classification only). A second label records any vocabulary constraint used at test: lexicon, grammar or language model fixed before testing, none, or not stated. Boundary: versions counted once; cited decoders without source text are listed but not labelled; perception, synthesis and tracking-only work excluded.
- Used in: [Visual Words for Automatic Lip-Reading](../../reviews/visual-words-for-automatic-lip-reading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip Localization and Viseme Classification for Visual Speech Recognition (ALiFE) |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Visual Speech Recognition (InTech book chapter) |  |  |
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
| isca-cisar05_avsp |  |  |
| Development and Testing of New Combined Visual Speech Parameterization |  |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition |  |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition |  |  |
| Bilingual corpus for AVASR using multiple sensors and depth information |  |  |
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
| Speechreading using shape and intensity information |  |  |
| isca-marcheret04-interspeech |  |  |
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
| See me, hear me: integrating automatic speech recognition and lip-reading |  |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database |  |  |
| Using Aerial and Geometric Features in Automatic Lip-reading |  |  |
| Lip-reading based on a fully automatic statistical model |  |  |
| 3D lip tracking and co-inertia analysis for improved robustness of audio-video automatic speech recognition |  |  |
| The challenge of multispeaker lip-reading |  |  |
| Automatic computer lip-reading using fuzzy set theory |  |  |
| HIT-AVDB-II: A New Multi-view and Extreme Feature Cases Contained Audio-Visual Database for Biometrics |  |  |
| Lip-reading of Japanese Vowels Using Neural Networks |  |  |
| Petajan 1984, Automatic lipreading to enhance speech recognition (PhD thesis) |  |  |
| Bregler and Konig 1994, Eigenlips for robust speech recognition |  |  |
| Belongie and Weber 1995, Recognising spoken words from lip movement |  |  |
| Luettin, Thacker and Beet 1996, Visual speech recognition using active shape models and HMMs |  |  |
| Harvey et al. 1997, Lip reading from scale-space measurements |  |  |
| Luettin and Dupont 1998, Continuous audio-visual speech recognition |  |  |
| Sugahara et al. 2000, Personal computer based real time lip reading system |  |  |
| Luettin, Potamianos and Neti 2001, Asynchronous stream modeling for large vocabulary AVSR |  |  |
| Saenko, Darrell and Glass 2004, Articulatory features for robust visual speech recognition |  |  |
| Hazen et al. 2004, A segment-based audio-visual speech recognizer |  |  |
| Foo and Lian 2004, Recognition of visual speech elements using adaptively boosted HMM |  |  |
| Wang et al. 2004, A real-time automatic lip-reading system |  |  |
| Leszczynski and Skarbek 2005, Viseme recognition: a comparative study |  |  |
| Saenko et al. 2005, Production domain modeling of pronunciation for visual speech recognition |  |  |
| Arsic and Thiran 2006, Mutual information eigenlips for audio-visual speech recognition |  |  |
| Sagheer et al. 2006, Appearance feature extraction versus image transform-based approach for VSR |  |  |
| Yau, Kumar and Arjunan 2006, Voiceless speech recognition using dynamic visual speech features |  |  |
| Hazen 2006, Visual model structures and synchrony constraints for AVSR |  |  |
| Kumar, Chen and Stern 2007, Profile view lip reading |  |  |
| Alizadeh et al. 2008, Lip feature extraction and reduction for HMM-based visual speech recognition systems |  |  |
| Lucey and Sridharan 2008, A visual front-end for a continuous pose-invariant lip-reading system |  |  |
| Yu 2008, Manifold based visual speech units for visual speech recognition (PhD thesis, Dublin City University) |  |  |
| Jun and Hua 2009, Research on visual speech feature extraction |  |  |

## lip-reading-phoneme-versus-viseme-word-units

- Table: [`lip-reading-phoneme-versus-viseme-word-units.csv`](lip-reading-phoneme-versus-viseme-word-units.csv) (3268 slot-filled, 253 pattern match, usual design in 1, 2 read in full)
- Inclusion rule: Lip-reading decoders in the one filtered population; a decoder has the design when its own experiment recognises words from the same visual data with phoneme units and with viseme units and compares them. Boundary: viseme maps compared only among themselves, phoneme-versus-viseme classification without word recognition, viseme against whole-word units, and lexical simulations without a recogniser are recorded as related designs. One filtered lip-reading decoder population (the record names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; non-decoders removed by a checked list and a recognizer-term filter; versions merged by key and real title; target excluded), dated against 2016-04 (Image and Vision Computing, online April 2016): 134 prior with text (before 2015-10), 12 [concurrent] (2015-10 to 2016-10), 718 [later], 1 date unresolved. Lip-reading decoders the target cites that the collection lacks (21, among them Hazen 2006, Goldschen et al. 1994, Luettin and Thacker 1997, Yu 2008, Pei et al. 2013) are listed as prior decoders without text and get no design label; Hilder et al. 2010 is excluded (viseme clustering, no recogniser).
- Used in: [Visual Units and Confusion Modelling for Automatic Lip-reading](../../reviews/visual-units-and-confusion-modelling-for-automatic-lip-reading/)

## lipreading-data-driven-visual-class-grouping

- Table: [`lipreading-data-driven-visual-class-grouping.csv`](lipreading-data-driven-visual-class-grouping.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Studies that recognise, or derive for recognition, grouped visual speech classes (visemes, viseme-like groups of phonemes or letters, lip-shape classes) from lip video or lip-shape features, merged by real title. The design compared is how the grouping is obtained: data-driven (clustering of visual features, trajectories or recognizer confusions) versus a fixed linguistic or perceptual map taken as given. Excluded: synthesis and animation, morphology or phonetic analysis without a recognizer, non-video signals, reviews, and decoders whose classes are words, letters or sentences with no grouping (every work the target cites falls here). Dates: target first public 2025-06-13 (Sensors, online; received 2025-04-19; no preprint found); prior before 2024-12-13; [concurrent] 2024-12-13 to 2025-12-13; [later] after.
- Used in: [Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading](../../reviews/automatic-viseme-vocabulary-construction-to-enhance-continuous-lip-reading/), [Unsupervised Clustering and Ensemble Learning for Classifying Lip Articulation in Fingerspelling](../../reviews/unsupervised-clustering-and-ensemble-learning-for-classifying-lip-articulation-in-fingerspelling/)

| Paper | Year | Evidence |
| --- | --- | --- |
| isca-shdaifat01_eurospeech |  |  |
| arxiv-1301.4558 |  |  |
| isca-melenchon07-viseme |  |  |
| isca-hilder10_avsp |  |  |
| isca-karpov10_interspeech |  |  |
| doi-10.5220-0003731903220329 |  |  |
| arxiv-1710.01093 |  |  |
| isca-bear15b_avsp |  |  |
| doi-10.1016-j.imavis.2016.03.003 |  |  |
| arxiv-1710.01169 |  |  |
| arxiv-1704.08035 |  |  |
| arxiv-1805.02924 |  |  |
| arxiv-1805.02934 |  |  |
| doi-10.17586-2226-1494-2018-18-2-346-349 |  |  |
| arxiv-1909.07147 |  |  |
| pmc-8659639-vis2word |  |  |
| arxiv-2104.04784 |  |  |
| acl-2023-848-univpm |  |  |
| arxiv-2307.10157 |  |  |
| t:koller2014readmylips |  |  |
| arxiv-2501.04204 |  |  |
| arxiv-2509.16023 |  |  |
| arxiv-2607.08236 |  |  |
| arxiv-2604.00982 |  |  |
| arxiv-2603.03811 |  |  |
| doi-10.3390-electronics15122677 |  |  |

## listened-speech-noninvasive-text-and-speech-output

- Table: [`listened-speech-noninvasive-text-and-speech-output.csv`](listened-speech-noninvasive-text-and-speech-output.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of listened (heard) speech from non-invasive recordings (scalp EEG or MEG) whose output is generated language (a word, character or phoneme sequence, including sentence text) or acoustic speech (mel spectrogram, MFCC, waveform). Boundary: closed-set classification or retrieval of heard items, envelope-only reconstruction, auditory attention and match-mismatch tasks, reading, production or imagery tasks, intracranial and fMRI recordings, datasets without a decoder, reviews and neurophysiology studies are excluded; versions and further reports of one study are merged; works the target cites are screened by the same rule, including those with no source text in the collection. One population for M02, M08 and M12.
- Used in: [Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction](../../reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction/), [MindVoice: Reconstructing intelligible speech from non-invasive neural signals with pretrained priors](../../reviews/mindvoice-reconstructing-intelligible-speech-from-non-invasive-neural-signals-with-pretrained-priors/), [Toward Fully-End-to-End Listened Speech Decoding from EEG Signals](../../reviews/toward-fully-end-to-end-listened-speech-decoding-from-eeg-signals/)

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

## locked-in-bci-communication-output

- Table: [`locked-in-bci-communication-output.csv`](locked-in-bci-communication-output.csv) (None slot-filled, 101 pattern match, usual design in 4, 8 read in full)
- Inclusion rule: Primary studies in which at least one person with ALS or locked-in syndrome (LIS or CLIS) communicates online through a brain signal (any recording: EEG, fNIRS, ECoG, intracortical), giving yes/no answers, commands, speech sounds or text. Boundary: reviews, perspectives, ethics papers and offline decoding studies are excluded; eye-tracking and EOG systems are excluded; studies whose participants have other conditions only (spinal cord injury) are excluded; versions and further reports of one study are merged by title; every decoder the target cites is screened by the same rule, also without source text in the collection; candidates come from a keyword screen of the index (ALS, locked-in or CLIS with BCI, communication or speller terms) and a main-text keyword search for completely locked-in or CLIS over all source texts. Design compared: the output the participant produces (binary answers, commands, speech sounds, text), and whether any participant was in CLIS.
- Used in: [Spelling interface using intracortical signals in a completely locked-in patient enabled via auditory neurofeedback training](../../reviews/spelling-interface-using-intracortical-signals-in-a-completely-locked-in-patient-enabled-via-auditor/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1038-s41591-026-04414-6 |  |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome | 2014 |  |
| Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS. | 2016 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |
| High performance communication by people with paralysis using an intracortical brain-computer interface | 2017 |  |
| Cortical control of a tablet computer by people with paralysis | 2018 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2024 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Longevity of a Brain-Computer Interface for Amyotrophic Lateral Sclerosis | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Visual ERP-based brain–computer interface use with severe physical, speech and eye movement impairments: case studies | 2025 |  |
| Stable speech BCI performance during slow progression of ALS | 2025 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Implanted brain-computer interface functionality during nighttime in late-stage amyotrophic lateral sclerosis | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| The challenge of controlling an auditory BCI in the case of severe motor disability | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience | 2021 |  |
| High performance communication by people with paralysis using an intra | 2015 |  |
| nosrc-guger2017 |  |  |
| nosrc-okahara2018 |  |  |
| nosrc-jarosiewicz2015 |  |  |
| nosrc-milekovic2018 |  |  |
| nosrc-kennedy1998 |  |  |
| nosrc-birbaumer1999 |  |  |
| nosrc-kubler2005 |  |  |
| nosrc-sellers2006 |  |  |
| nosrc-sellers2010 |  |  |
| nosrc-wolpaw2018 |  |  |
| nosrc-nijboer2008 |  |  |
| nosrc-mccane2014 |  |  |
| nosrc-murguialday2011 |  |  |
| nosrc-demassari2013 |  |  |
| nosrc-hill2006 |  |  |
| nosrc-kubler2009 |  |  |
| nosrc-liu2025 |  |  |
| nosrc-gallegosayala2014 |  |  |

## multi-talker-av-recognition-face-attributed-output

- Table: [`multi-talker-av-recognition-face-attributed-output.csv`](multi-talker-av-recognition-face-attributed-output.csv) (3271 slot-filled, 101 pattern match, usual design in 6, 7 read in full)
- Inclusion rule: Audio-visual speech recognizers whose test input contains two or more simultaneously transcribed talkers (overlapped or multi-talker speech) and whose output transcripts are tied to talkers, merged by real title, plus every decoder the target cites. Boundary: single-target systems that treat interfering speech as noise, multi-person video with one talker at a time, separation or extraction without transcription, active speaker detection or diarization without transcription, synthesis, datasets, perception studies and audio-only systems are excluded.
- Used in: [Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video](../../reviews/unified-audio-visual-modeling-for-recognizing-which-face-spoke-when-and-what-in-multi-talker-overlap/), [Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants](../../reviews/unified-audio-visual-modeling-to-recognize-which-face-spoke-when-and-what-in-scenarios-with-on-and-o/)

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

## neural-decoder-confidence-gated-output

- Table: [`neural-decoder-confidence-gated-output.csv`](neural-decoder-confidence-gated-output.csv) (3268 slot-filled, 6 pattern match, usual design in 3, 4 read in full)
- Inclusion rule: Language or communication decoders driven by a neural recording (EEG, MEG, ECoG, intracortical, fMRI, fNIRS) that accept, withhold, stop or expand their output according to a confidence or uncertainty score of the decoded content (dynamic stopping, confidence thresholds, abstention, prediction sets, conformal calibration). Boundary: thresholds used only to detect speech events or set a class decision, statistical, artefact or atlas thresholds, motor, perception and neurofeedback tasks, reviews, perspectives and measure proposals, and gating mentioned only as future work or in descriptions of other studies are excluded; versions of one study count once; works in the target's reference list are screened by the same rule, including those with no source text in the collection.
- Used in: [Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment](../../reviews/brain-inspired-cascaded-eeg-speech-decoding-with-conformal-calibration-and-adaptive-exit-simulation/), [Confidence-Ordering Reversal under Contextual Priors in Neural Decoding](../../reviews/confidence-ordering-reversal-under-contextual-priors-in-neural-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding | 2026 |  |
| Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment | 2026 |  |
| Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment | 2026 |  |
| Probabilistic Co-Control in Brain-Computer Interfaces: Uncertainty as a Control Signal in Brain-to-Text Decoding | 2026 |  |
| Comparing P300 flashing paradigms in online typing with language models | 2025 |  |
| Near-optimal P300 speller performance using large language models: A multi-model analysis with performance bounds | 2026 |  |
| Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome | 2014 |  |
| A Cheonjiin Layout Mental Speller: Developing a Simple and Cost-Effective EEG-Based Brain-Computer Interface System | 2026 |  |
| Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition | 2026 |  |
| Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition |  |  |
| Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition | 2026 |  |
| Confidence-aware neural decoding of overt speech from EEG: Toward robust brain-computer interfaces | 2026 |  |
| Limits of trial-adaptive neural language fusion across large language models in P300 brain computer interfaces | 2026 |  |

## neural-speech-mode-classification

- Table: [`neural-speech-mode-classification.csv`](neural-speech-mode-classification.csv) (3268 slot-filled, 27 pattern match, usual design in 29, 6 read in full)
- Inclusion rule: Neural classifiers whose output is a speech state: speech present versus absent (frame, event or trial level) or a choice among speech modes (production, perception, imagery, mouthing, reading), from EEG, MEG, ECoG, sEEG, intracortical or fNIRS recordings, in any speech mode. Boundary: content decoders (words, phonemes, sentences) without a speech-state output, neuroscience or connectivity analyses without a classifier, fMRI, acoustic voice activity detection, reviews and papers that only cite a classifier are excluded; versions and multiple reports of one experiment merged by title; studies known only from reference lists or summaries counted as prior without source text; first-public dates from the earliest version. One population serves M08 and M03.
- Used in: [Speech mode classification from electrocorticography: transfer between electrodes and participants](../../reviews/speech-mode-classification-from-electrocorticography-transfer-between-electrodes-and-participants/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| MindGPT: Advancing Human-AI Interaction with Non-Invasive fNIRS-Based Imagined Speech Decoding |  |  |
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
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Mimed speech as an intermediary state between overt and imagined speech production in an electrocorticography study | 2025 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Decoding speech intent from non-frontal cortical areas | 2025 |  |
| doi-10.1088-1741-2552-adf2de |  |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Imagined speech can be decoded from low- and cross-frequency features in perceptual space | 2021 |  |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 |  |
| doi-10.1101-2024.03.16.585337 |  |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| doi-10.1101-2025.04.24.25326368 |  |  |
| doi-10.1109-tnsre.2022.3207624 | 2022 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Don't put words in my mouth: speech perception can falsely activate a brain-computer interface | 2025 |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings | 2019 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface | 2018 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech | 2012 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| The “Sound of Silence” in EEG — Cognitive voice activity detection |  |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| Speech mode classification from electrocorticography: transfer between electrodes and participants | 2025 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Don't put words in my mouth: Speech perception can generate False Positive activations in speech motor cortex | 2024 |  |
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
| Decoding speech intent from non-frontal cortical areas | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal language | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Don’t put words in my mouth: speech perception can falsely activate a brain-computer interface | 2025 |  |
| Mimed speech as an intermediary state between overt and imagined speech | 2025 |  |
| Mimed speech as an intermediary state between overt and imagined speech production in an electrocorticography study | 2025 |  |
| Mimed speech as an intermediary state between overt and imagined speech production in an electroencephalography study | 2025 |  |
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
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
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
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG | 2022 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages | 2024 |  |
| Speech mode classi | 2025 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |

## neural-speech-synthesis

- Table: [`neural-speech-synthesis.csv`](neural-speech-synthesis.csv) (3268 slot-filled, 35 pattern match, usual design in 11, 2 read in full)
- Inclusion rule: Include studies that decode continuous acoustic representations (spectrograms, MFCC or vocoder features, formants) from non-acoustic neural signals (ECoG, sEEG, intracortical electrodes, EEG, MEG, etc.) associated with speech production (overt, mouthed, attempted, imagined) and either output them as speech or evaluate them in a form convertible to speech. Boundary: exclude studies that reconstruct heard speech from activity during listening (perception). Exclude those that only decode text and then read it aloud with a standard speech synthesizer. Exclude BCIs that operate a synthesizer through limb motor imagery or the like, since this is not activity associated with speech production. Exclude matches in reviews, ethics papers or citations only. Count different versions of the same study as one item.
- Used in: [A high-performance neuroprosthesis for speech decoding and avatar control](../../reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/), [An instantaneous voice-synthesis neuroprosthesis](../../reviews/an-instantaneous-voice-synthesis-neuroprosthesis/), [Decoding spectrotemporal features of overt and covert speech from the human cortex](../../reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex/), [Speech synthesis from neural decoding of spoken sentences](../../reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework | 2022 | Ledger |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG | 2025 | Introduction (matched passage) |
| arxiv-2512.04618 |  | Ledger (study aim) |
| Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction | 2026 | Ledger (study aim) |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 | Title |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 | Title |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 | Title |
| doi-10.1038-s41586-019-1119-1 |  | Methods「Neural decoder」「Speech synthesis from acoustic features」 |
| doi-10.1038-s41586-025-09127-3 |  | Ledger (study aim) |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks |  | Title, Abstract |
| Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach | 2021 | Ledger (study aim) |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 | Introduction, Methods |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 | Introduction, Methods |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 | Methods |
| MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction | 2025 | Ledger (study aim) |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 | Ledger (study aim) |
| A neural speech decoding framework leveraging deep learning and speech | 2025 | Main text (matched passage) |
| A wireless brain-machine interface for real-time speech synthesis | 2009 | Introduction, Methods |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 | Introduction, Methods |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 | Introduction, Methods |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks | 2019 | Title, Abstract |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 | Methods |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 | Methods |

## neural-text-output-unit

- Table: [`neural-text-output-unit.csv`](neural-text-output-unit.csv) (3268 slot-filled, 145 pattern match, usual design in 63, 5 read in full)
- Inclusion rule: Neural decoders (ECoG, intracortical, sEEG, EEG, MEG) that output text and report a word, character or phoneme error rate. The design compared is the unit the decoder emits before any lexicon or language model: characters, phonemes, or whole words / sentence classes. Boundary: a paper is counted under every unit its text names; handwriting and spelling BCIs count as characters; count versions once.
- Used in: [Brain2Char: a deep architecture for decoding text from brain recordings](../../reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/), [Machine translation of cortical activity to text with an encoder-decoder framework](../../reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework/)

## non-acoustic-signal-to-speech-output-route

- Table: [`non-acoustic-signal-to-speech-output-route.csv`](non-acoustic-signal-to-speech-output-route.csv) (3268 slot-filled, 144 pattern match, usual design in 3, 7 read in full)
- Inclusion rule: Studies that produce audible speech (waveform or vocoder/spectral parameters rendered as audio) from non-acoustic speech-production signals measured on the speaker (ultrasound, lip video together with such signals, EMA/PMA, EMG, EPG, neural recordings), classified by output route: recognition then synthesis (phones or words are recognized and a unit-selection, concatenative or text-to-speech synthesizer renders them) versus direct mapping (frame-wise regression, GMM, neural network or lookup from signal features to acoustic parameters). Boundary: exclude talking-head or face animation, acoustic-to-articulatory inversion, articulatory synthesizers driven by model parameters or text rather than measured signals, conversion from acoustic input (NAM, whisper, electrolarynx), and reviews; versions count once; earlier versions of the target system are merged with the target.
- Used in: [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../../reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/), [EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals](../../reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals/), [Generating Intelligible Audio Speech From Visual Speech](../../reviews/generating-intelligible-audio-speech-from-visual-speech/), [Reconstructing intelligible audio speech from visual speech features](../../reviews/reconstructing-intelligible-audio-speech-from-visual-speech-features/)

## noninvasive-perceived-word-output

- Table: [`noninvasive-perceived-word-output.csv`](noninvasive-perceived-word-output.csv) (3268 slot-filled, 503 pattern match, usual design in 11, 4 read in full)
- Inclusion rule: Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening to or reading words, sentences or stories), any decoder type. Boundary: a study that also decodes imagined or spoken items counts when it decodes a perception condition; excluded are production-only tasks (imagined, covert, mimed, spoken, typed), reviews, datasets without a decoder, neurophysiology or clinical studies without a language decoder, acoustic or envelope reconstruction, attention decoding, sub-word units only (phonemes, vowels, letters), selection spellers and other signals (fMRI, fNIRS, intracranial). Versions and further reports of one study are merged. Novelty checks use a whole-wiki full-text scan across all signals. prior = first public before 2024-06; [concurrent] 2024-06 to 2025-06 (target first public 2024-12, arXiv:2412.17829); [later] after 2025-06.
- Used in: [Towards decoding individual words from non-invasive brain recordings](../../reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings/)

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

## paralinguistic-output-from-production-signals

- Table: [`paralinguistic-output-from-production-signals.csv`](paralinguistic-output-from-production-signals.csv) (3268 slot-filled, 99 pattern match, usual design in 12, 4 read in full)
- Inclusion rule: Include studies that infer a paralinguistic property of the speaker or utterance (affect or emotion, speaker identity, speaking mode, prosody, intonation or pitch) from a non-acoustic speech-production signal recorded while speaking (EMG, EMA, ultrasound, real-time MRI, electropalatography, strain sensors, ECoG or intracortical recordings). Boundary: acoustic-only and face-video audiovisual emotion recognition are excluded; facial EMG or EEG emotion recognition without speech production is excluded; F0 or prosody counts only when reported as an output; surveys are pattern matches only; versions of one study count once.
- Used in: [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../../reviews/affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/), [Convolutional Neural Network-Based Age Estimation Using B-Mode Ultrasound Tongue Image](../../reviews/convolutional-neural-network-based-age-estimation-using-b-mode-ultrasound-tongue-image/)

## perceived-speech-noninvasive-decoder-output

- Table: [`perceived-speech-noninvasive-decoder-output.csv`](perceived-speech-noninvasive-decoder-output.csv) (3268 slot-filled, 581 pattern match, usual design in 8, 3 read in full)
- Inclusion rule: Decoders that classify or identify heard speech (spoken words, syllables, sentences, stories, speech categories, time segments of a heard narrative, or the attended talker or stream) from non-invasive recordings (scalp EEG, MEG, fMRI, fNIRS), scored on single trials, segments or trial averages. Boundary: production, imagery, reading and lip-reading tasks; activation, ERP, encoding or connectivity studies without a decoder; envelope tracking used only to predict intelligibility; non-speech sounds only; and reviews are excluded. Versions of one study count once. The same population is used for M03, M05, M08 and M12.
- Used in: [Speech Recognition via fNIRS Based Brain Signals](../../reviews/speech-recognition-via-fnirs-based-brain-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| What Was I Thinking? Using Multi-Voxel Pattern Analysis to Identify Shared Neural Representations Between External and Internal Speech | 2017 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding Speech Perception by Native and Non-Native Speakers Using | 2013 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| Robust decoding of selective auditory attention from MEG in a competin | 2015 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Functional and spatial segregation within the inferior frontal and superior temporal cortices during listening, articulation imagery, and production of vowels | 2017 |  |
| Decoding four different sound-categories in the auditory cortex using functional near-infrared spectroscopy | 2016 |  |
| Attentional selection in a cocktail party environment can be decoded from single-trial EEG | 2015 |  |
| Decoding spatial attention with EEG and virtual acoustic space | 2017 |  |
| A Graphical Model for Online Auditory Scene Modulation Using EEG Evidence for Attention. | 2017 |  |
| A Reduced-Dimension fMRI Shared Response Model | 2015 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach | 2017 |  |
| Sensorimotor Representation of Speech Perception. Cross-Decoding of Place | 2018 |  |

## rf-ssr-output-granularity

- Table: [`rf-ssr-output-granularity.csv`](rf-ssr-output-granularity.csv) (3268 slot-filled, 33 pattern match, usual design in 5, 3 read in full)
- Inclusion rule: Radar or RF silent-speech and speech recognition studies (same population as M05 rf-articulator-sensing-placement, plus papers whose text mentions RF or FMCW sensing); the design compared is the output: a class label from a closed list of vowels, words, commands or sentences, versus a variable-length token sequence decoded into words and scored by WER. Boundary: a paper counts under every output it reports; classification over a fixed list of sentences counts as closed set; pattern counts include related-work mentions, so they are upper bounds.
- Used in: [Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter](../../reviews/lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter/)

## rtmri-decoder-output

- Table: [`rtmri-decoder-output.csv`](rtmri-decoder-output.csv) (3268 slot-filled, 88 pattern match, usual design in 16, 3 read in full)
- Inclusion rule: Vocal-tract MRI studies (real-time, dynamic or cine MRI; 88 unique ledger studies whose ledger text names rtMRI, real-time or dynamic MRI, MRI-TIMIT, USC-TIMIT or the Vocal Tract Morphology MRI database), classified by what the study outputs: a descriptive analysis, an intermediate signal (contours, parameters), a phone/VCV/articulation-class label or class sequence, synthesized speech, or text scored by WER/CER/PER. Boundary: fMRI and structural-only MRI are outside unless the ledger names one of the rtMRI terms; synthesized speech scored by ASR WER counts as speech output, not text; a study can match several designs (full-text pattern counts, upper bounds); versions count once.
- Used in: [Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders](../../reviews/reconstructing-speech-from-real-time-articulatory-mri-using-neural-vocoders/), [Silent Speech and Emotion Recognition from Vocal Tract Shape Dynamics in Real-Time MRI](../../reviews/silent-speech-and-emotion-recognition-from-vocal-tract-shape-dynamics-in-real-time-mri/)

## surface-emg-speech-synthesis

- Table: [`surface-emg-speech-synthesis.csv`](surface-emg-speech-synthesis.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Systems that produce audible speech (waveform or vocoder or spectral parameters rendered as audio) from surface EMG of the speaker's articulatory muscles, by direct mapping or by recognition then synthesis, classified by the unit they can output (phonemes or words from a small set versus read sentences) and by the speaking mode tested. Boundary: EMG recognizers with text or class output form the comparison population of all EMG speech decoders; EMG used beside audio, face-animation output, non-speech EMG and reviews are excluded; versions once.
- Used in: [Synthesizing Speech from Electromyography using Voice Transformation Techniques](../../reviews/synthesizing-speech-from-electromyography-using-voice-transformation-techniques/)

## ultrasound-to-speech-excitation-source

- Table: [`ultrasound-to-speech-excitation-source.csv`](ultrasound-to-speech-excitation-source.csv) (3268 slot-filled, 51 pattern match, usual design in 3, 9 read in full)
- Inclusion rule: Studies in the population above that output audio, classified by where the excitation (F0, voicing) comes from: predicted from the articulatory input, a constant or template not taken from the test utterance, noise excitation, or copied from the test utterance's own recording (audio or EGG); implicit in a predicted mel spectrogram.
- Used in: [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../../reviews/an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/), [DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface](../../reviews/dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface/), [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../../reviews/ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/)

| Paper | Year | Evidence |
| --- | --- | --- |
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

## unvoiced-input-converter-output-voicing

- Table: [`unvoiced-input-converter-output-voicing.csv`](unvoiced-input-converter-output-voicing.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Systems converting non-audible murmur, whispered or other body-conducted unvoiced speech into audible speech audio, merged by real title, plus every converter the target cites; candidates: records whose component text matches the keyword pattern of the murmur and whisper conversion topic tables, and records whose main text names whispered output or noise excitation next to murmur, body-conducted, ultrasound, EMG or articulatory input (whole collection). Each study is classified by the voicing of its output: voiced speech with F0 estimated from the input, voiced speech with F0 from elsewhere, or whispered (noise-excited) output. Boundary: electrolaryngeal and other voiced artificial-source input, recognizers, analysis studies, normal-to-whisper synthesis, corpora and overviews are excluded; synthesizers from non-acoustic signals are checked for the same design but excluded from the count.
- Used in: [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../../reviews/improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/)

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
| Whispered speech to neutral speech conversion using bidirectional LSTMs | 2018 |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs |  |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement | 2013 |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement based on Real-Time Statistical Voice Conversion |  |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion | 2018 |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models | 2025 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models |  |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones | 2015 |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones in Noisy Environments |  |  |
| Improvement to a NAM captured whisper-to-speech system | 2008 |  |
| 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |
| Improving Intelligibility of Enhanced Non-Audible Murmur Speech in Noisy Environments | 2015 |  |
| Improving intelligibility of Nonaudible Murmur Enhancement in Noisy Environments / 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |
| リアルタイム統計的声質変換のDSP上への実装 (Real-time statistical voice conversion implementation on DSP) | 2013 |  |
| Silent Communication: whispered speech-to-clear speech conversion | 2010 |  |
| Acoustic compensation method for accepting different recording devices in body-conducted voice conversion | 2010 |  |
| Reconstruction of Speech from Whispers (Morris and Clements, Medical Engineering & Physics 2002) | 2002 |  |

## viseme-map-recognition-units

- Table: [`viseme-map-recognition-units.csv`](viseme-map-recognition-units.csv) (3268 slot-filled, 139 pattern match, usual design in 14, 7 read in full)
- Inclusion rule: Lip-reading, VSR or AVSR decoders of the one filtered population (ledger names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; non-decoders removed by a checked list and a recognizer-term filter; versions merged by ledger key and real title), classified by the recognition unit their full text names: viseme units (viseme models, classes or recognizers), phoneme units, continuous-speech setting, data-driven viseme derivation (clustering or confusions), and a comparison of two or more viseme sets or unit inventories as recognition units. Boundary: a study counts under every design its text names, related-work mentions included (pattern match, upper bound); perception-only viseme studies and talking-head synthesis are outside the population; versions count once; dated against 2012-02; the same group's EUSIPCO 2011 paper, absent from the ledger, is added by citation tracking from the target's reference list.
- Used in: [Comparing Phonemes and Visemes with DNN-based Lipreading](../../reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading/), [Lip Reading Sentences Using Deep Learning With Only Visual Cues](../../reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues/), [Phoneme-to-Viseme Mapping for Visual Speech Recognition](../../reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition/), [Phoneme-to-viseme mappings: the good, the bad, and the ugly](../../reviews/phoneme-to-viseme-mappings-the-good-the-bad-and-the-ugly/), [Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?](../../reviews/which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading/)

## visually-estimated-audio-representation

- Table: [`visually-estimated-audio-representation.csv`](visually-estimated-audio-representation.csv) (3268 slot-filled, 36 pattern match, usual design in 8, 3 read in full)
- Inclusion rule: The same 14 prior studies (first public before 2006-03; visible face or mouth measurements fitted to acoustic speech features), labelled by the acoustic features they estimate or correlate and by whether they compare acoustic representations for how well the face predicts them. Boundary as in the M06 topic.
- Used in: [Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise](../../reviews/analysis-of-correlation-between-audio-and-visual-speech-features-for-clean-audio-feature-prediction/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Statistical Analysis of the Relationship between Audio and Video Speech Parameters for Australian English | 2003 |  |
| doi-10.1155-s1110865702206046 | 2002 |  |
| isca-foucher98_avsp | 1998 |  |
| Analysis of audio-video correlation in vowels in Australian English | 2001 |  |
| isca-potamianos03_avsp | 2003 |  |
| Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models | 1999 |  |
| Audio-visual speech enhancement with AVCDCN (audio-visual codebook dependent cepstral normalization) | 2002 |  |
| Audio-visual speech sources separation | 2002 |  |
| isca-sodoyer03_avsp | 2003 |  |
| Audiovisual Speech Enhancement Based on the Association between Speech Envelope and Video Features | 2003 |  |
| Articulatory synthesis using corpus-based estimation of line spectrum pairs | 2005 |  |

## vsr-output-token-unit

- Table: [`vsr-output-token-unit.csv`](vsr-output-token-unit.csv) (3268 slot-filled, 633 pattern match, usual design in 120, 5 read in full)
- Inclusion rule: Same population as M06. The design compared is the output unit of open-vocabulary sentence-level lip reading: characters, sub-word tokens (WordPiece, SentencePiece/unigram, BPE), phonemes or visemes, or closed-set word classes. Boundary: word classification on LRW-type isolated words is counted as word classes, not as an open-vocabulary unit; a paper counts under every unit its text names as an output; reviews count as pattern matches only.
- Used in: [LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models](../../reviews/lipreading-with-3d-2d-cnn-blstm-hmm-and-word-ctc-models/), [Sub-word Level Lip Reading With Visual Attention](../../reviews/sub-word-level-lip-reading-with-visual-attention/)
