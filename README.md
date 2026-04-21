Assessment Configuration Management System
Project Overview
This repository contains the Assessment Configuration Management module, developed for an AI-based Interview Monitoring and Evaluation System. The primary objective of this module is to separate assessment logic—such as question distribution, timing constraints, and scoring parameters—from the application code. This allows for real-time updates to interview criteria without requiring a system restart or code deployment.

Core Functionalities
Centralized Configuration: All operational parameters are defined within a single JSON file, serving as the source of truth for the assessment engine.

Dynamic Loading Engine: A Python-based loader translates external JSON data into usable application variables at runtime.

Interactive Evaluation: The system prompts the user to enter raw candidate scores (Technical and Behavioral) during the execution phase.

Role-Based Weighted Scoring: The system calculates a final percentage based on distinct weights assigned to specific job roles.

Data Integrity Validation: Includes built-in logical checks to ensure that scoring weights are mathematically valid and that all required parameters are present before the assessment begins.

Project Structure
main.py: The execution entry point that manages the user interface, accepts manual score inputs, and generates evaluation reports.

config_loader.py: The library responsible for safe file handling, data retrieval, and logical validation.

config.json: The configuration file containing the specific rules for the interview session.

Technical Implementation
Language: Python 3.x

Architecture: Modular / Config-Driven Design

Environment: VS Code

Installation and Usage
Clone the repository to your local workspace.

Ensure the configuration file (config.json) is present in the root directory.

Execute the system using the following command:

python main.py

Enter the desired configuration filename when prompted.

Provide the candidate's raw scores for Technical and Behavioral categories to receive a weighted evaluation and decision.

Author
Rameshwari Kulkarni