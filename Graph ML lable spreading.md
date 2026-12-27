# Graph ML - Label Spreading

## Project: PhishGraph

### 1. Introduction

Label Spreading is a semi-supervised machine learning algorithm. It uses both labelled and unlabelled data to predict the class of unknown samples.

In PhishGraph, it can help classify websites as phishing or legitimate based on similarities between website data.

### 2. What is Label Spreading?

Label Spreading is a graph-based learning technique. It creates relationships between similar data samples and spreads known labels to unlabelled samples.

It helps the model learn from available labelled examples.

### 3. Working Process

1. Collect website URL data.
2. Extract important website features.
3. Assign labels to known websites.
4. Calculate similarity between samples.
5. Create a similarity graph.
6. Apply the Label Spreading algorithm.
7. Predict labels for unlabelled samples.

### 4. Example

Consider three websites:

- Website A - Phishing
- Website B - Legitimate
- Website C - Unknown

If Website C is more similar to phishing websites, the algorithm may classify it as phishing.

If it is more similar to legitimate websites, it may classify it as legitimate.

This is an example. Actual results depend on the training data and similarity calculation.

### 5. Advantages

- Uses labelled and unlabelled data.
- Reduces the need to label every sample manually.
- Uses similarity between data samples.
- Supports semi-supervised learning.

### 6. Limitations

- Depends on the quality of input data.
- Incorrect labels can affect predictions.
- Requires a meaningful similarity graph.
- Must be tested with separate data.

### 7. Workflow

```text
Website URL
     |
     v
Feature Extraction
     |
     v
Similarity Calculation
     |
     v
Similarity Graph
     |
     v
Label Spreading
     |
     v
ML Prediction
     |
     v
Fuzzy Logic
     |
     v
Final Risk Classification
```

### 8. Role in PhishGraph

Label Spreading helps estimate labels for unlabelled website samples using information from similar labelled samples.

The ML output can support the fuzzy-logic decision stage, which produces an understandable risk category.

### 9. Conclusion

Label Spreading is an important semi-supervised learning technique that uses similarity relationships to predict unknown labels. In PhishGraph, it supports phishing website detection by analysing similarities between website samples.
