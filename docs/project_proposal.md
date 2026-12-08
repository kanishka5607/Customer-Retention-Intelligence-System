# Project Proposal

## Title
Customer Retention Intelligence System: An Explainable Machine Learning-Based Telecom Customer Churn Prediction and Retention Recommendation Platform

## Problem statement
Telecom companies lose revenue when customers cancel their services, and they often notice only after the customer has gone. Retention teams cannot contact every customer, so they need to know which customers to prioritize and why those customers may leave. This project builds a machine learning system that predicts churn probability, explains the main reasons behind each prediction, groups customers by risk, suggests retention actions, and estimates revenue at risk.

## Objectives
- Clean and analyze the telecom customer dataset
- Train and compare multiple ML models
- Evaluate with recall, precision, F1, ROC-AUC and PR-AUC
- Predict and explain churn for individual customers
- Segment customers by risk
- Suggest retention actions using explainable rules
- Estimate revenue at risk and simulate discount scenarios
- Monitor data drift and deliver everything in a working application

## Functional requirements
- FR1: Load and analyze data
- FR2: Clean and preprocess
- FR3: Train and compare models
- FR4: Predict churn
- FR5: Explain predictions
- FR6: Assign risk levels
- FR7: Recommend actions
- FR8: Estimate revenue at risk
- FR9: Simulate discounts
- FR10: Show behavior insights
- FR11: Monitor drift
- FR12: Generate reports

## Non-functional requirements
- NFR1: Usability
- NFR2: Reliability
- NFR3: Performance
- NFR4: Security
- NFR5: Maintainability
- NFR6: Error handling
- NFR7: Documentation

## Dataset
IBM Telco Customer Churn.
Limitations: single snapshot, no complaint data, no record of past retention offers.

## Architecture
- Part A (Google Colab): data, analysis, models, intelligence modules
- Part B (VS Code and GitHub): FastAPI, React, PostgreSQL
