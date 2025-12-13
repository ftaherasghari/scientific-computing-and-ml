# Handwritten Mathematical Symbol Classifier (EEL5840)

Team course project: classification of handwritten mathematical symbols using a CNN, plus a prototype pipeline that segments a handwritten equation image into symbols and reconstructs a predicted label sequence.

## Summary
- Task: multi-class classification of handwritten math symbols (e.g., x, √, +, −, =, π, Σ, …).
- Approach: preprocessing (inversion + cropping) + CNN classifier with tuning experiments.
- Outcome: reported accuracy ~95% on the course dataset.

## Dataset (high level)
- ~9k labeled symbol images collected for the course project.
- The project used a sanitized/augmented version of the dataset (details in the report).

## Preprocessing
- Inversion to standardize foreground/background.
- Automatic cropping to focus on the symbol (bounding-box style, threshold-based).
- Data augmentation to improve robustness.

## Model (high level)
- CNN with repeated convolution blocks (small kernels) + pooling + batch normalization.
- Dense layer + dropout + softmax output.
- Parameter sweeps / validation experiments to reduce overfitting.

## Prototype: equation reader
A companion pipeline segments a handwritten equation image into individual symbol crops (whitespace/region-based slicing + cropping), runs the classifier on each crop, and reconstructs the predicted symbol sequence.

## What’s in this repository
This public folder contains a portfolio summary only (no training code, models, or dataset).

## Report
A full course report exists, but I am not posting it publicly here because it is a jointly authored class deliverable and includes coauthor contact information.
If you would like to read the report, please contact me and I can coordinate sharing where appropriate.

## Code availability
The original implementation lives in a private course repository and is not mirrored here.
I can discuss the approach and (if appropriate) coordinate access to relevant portions subject to collaborator/course constraints.

## Context
This was a team course project completed as part of EEL5840.

## Acknowledgements
Thanks to the EEL5840 teaching team.
