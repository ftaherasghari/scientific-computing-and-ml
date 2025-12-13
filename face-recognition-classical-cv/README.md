# Face Recognition with Classical Computer Vision

Course-style project: face detection + face recognition using classical computer-vision features (no deep learning).

## Summary
This project implements a simple pipeline for:
- detecting faces in images (Haar cascade-style detector)
- extracting features for recognition (HOG-style features)
- training a lightweight classifier for identity recognition
- evaluating recognition accuracy on a small labeled set

## Pipeline (high level)
1. **Detection:** detect face regions and crop to a standardized size.
2. **Preprocessing:** grayscale + normalization (and optional histogram equalization).
3. **Features:** compute HOG-style descriptors on face crops.
4. **Classifier:** train a simple classifier (e.g., linear SVM / logistic regression / kNN).
5. **Evaluation:** report accuracy and inspect common failure modes (pose, lighting, occlusion).

## What’s in this repository
This folder will include:
- code for detection + feature extraction + training + evaluation
- example usage instructions

## Data note
I am not including any private or non-redistributable face datasets in this public repository.
If the original dataset cannot be shared, I will provide instructions to run the pipeline on a user-supplied dataset.

## Status
In progress: I am migrating and cleaning the project for this public portfolio repo.
