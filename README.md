# Real-time Aspect Sentiment Quad Predictions for Vietnamese Gameshow Comments on Youtube

This repository contains an academic project for **DS104** on aspect-based sentiment quad predictions (AQSP) for Vietnamese social media comments about Rap Viet candidates.

## Abstract

Reality shows have become an indispensable part of many people’s lives, they brings joy to many people. Some researchers have tried to use machine learning to exploit this data to apply to real life. In many studies, before NLP models have been used to experiment but traditional sentiment analysis can not detect the aspect of the entity, they can not optimize and exploit the full value contained in the data and Aspect-based sentiment analysis appeared. Aspect-based sentiment analysis has become popular in recent years and as an instinct humans are always searching for a challenge to improve what they have. In recent years, researchers have created a new approach to Aspect-based sentiment analysis called Aspect sentiment quad prediction. Existing studies usually consider the detection of partial sentiment elements, instead of predicting the four elements in one shot including the aspect category, aspect term, opinion term, and sentiment polarity. In this paper, we present a data set for the Aspect sentiment quad prediction task about one of the most popular shows in Vietnam called Rap Viet.

## Problem Statement

As a fine-grained opinion mining problem, aspect-based sentiment analysis (ABSA) aims to analyze sentiment information at the aspect level. Typically, in ABSA there are 4 elements involved: aspect category detect and category the aspect that is concerned to the entity, aspect term which can be either explicitly or implicitly mentioned in the given text, opinion term describe the opinion in the text that concerned to the aspect of the entity and sentiment polarity denoting the sentiment class. 

Lately, Aspect-based Sentiment Analysis has attracted a lot of attention with its technical approaches. Despite the popularity of ABSA, most ABSA models only attempt to perform partial prediction instead of providing a complete aspect-level sentiment picture. To do that researchers have found a new approach to ABSA called Aspect sentiment quad prediction (ASQP) aiming to predict all (aspect category, aspect term, opinion term, sentiment polarity) quads for a given opinionated sentence.

**Input**: a comment in Rap Viet video on YouTube.
**Output**: a quad including the aspect category, aspect term, opinion term, and sentiment polarity.

## Dataset

Our dataset was collected from YouTube videos about Rap Viet season 3 by using YouTube API provided by Google and Selenium library in Python. We chose Rap Viet because it is the most popular competitive reality show in Vietnam, it has many controversies from the viewers about many entities that appear in the show. Our dataset includes 3033 comments crawled from a playlist including 118 videos about Rap Viet in season 3. About sentiment polarity, we design it with 3 labels: Positive, Negative, and Neutral. For the aspect category detection, we design this subtask with 8 aspects including Candidate voice, Candidate flow, Candidate general, Candidate dancing, Examiner general, Show stage, Show general and Music. We also have an aspect named Others to detect spam or comments that do not have any aspect or sentiment.

We split the dataset into 4 species: train set with 2110 comments, validation set with 301 comments, test set with 301 comments, and stream set with 301 comments for simulating data streaming with Spark and Kafka.

<p align="center">
  <img src="docs/images/image1-aspect-sentiment-distribution.jpg" alt="Aspect and Sentiment distribution in the dataset">
</p>

The raw dataset files follow this format:

```text
comment tokens####[(aspect_category, aspect_term, sentiment_polarity, opinion_term), ...]
```

Main files:

- `data/raw/train_data.txt`
- `data/raw/dev_data.txt`
- `data/raw/test_data.txt`

## Method

We use the **Paraphrase Generation** method presented in **Aspect Sentiment Quad Predictions as a Paraphrase Generation paper (Zhang et al., 2021)**. With an input comment, aspect sentiment quad predictions (ASQP) aim to predict aspect category, aspect term, opinion term, and sentiment polarity. This method paraphrases the input comment to neglect unnecessary details and highlight the major sentiment elements: **Aspect category** là **Sentiment polarity** bởi vì **Aspect term** là **Opinion term**.

For Vietnamese text generation, we use two models: ViT5 and BARTPho.

## Main Experiments

The original experiments are preserved as notebooks:

- `notebooks/03_model_without_preprocessing.ipynb`
- `notebooks/04_model_with_preprocessing.ipynb`

The project compares model performance with and without Vietnamese text preprocessing.

Summary results from `results/preprocess/total_score.txt`:

| Model | Precision | Recall | F1 |
| :---: | :---: | :---: | :---: |
| ViT5 | 0.290909 | 0.306011 | 0.298269 |
| BARTPho | 0.308357 | 0.292349 | 0.300140 |

## Reports

The academic deliverables are available in `reports/`:

- `report.pdf`
- `slides.pptx`

## Project Structure

```text
.
├── data/                    # Train/dev/test files
├── notebooks/               # Training, preprocessing, Kafka, and inference notebooks
├── reports/                 # Final report and slides
├── results/                 # Evaluation outputs for preprocessing/no-preprocessing runs
├── src/
│   ├── dashboard/           # Streamlit dashboard
│   └── streaming_stimulation/           # Kafka producer/consumer scripts
├── requirements.txt
└── README.md
```

## Notes

- Large trained model checkpoints are not included in this repository.
- Notebook paths were preserved conceptually, but files were renamed with numeric prefixes for easier reading.
