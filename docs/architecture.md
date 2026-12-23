
# DPDP Shield – System Architecture

## 1. Overview

DPDP Shield is an AI-powered Indian Data Privacy and Protection Gateway.

It sits between client applications and external AI APIs to detect, classify, assess, and mask personal information before transmission.

The project is designed to align with relevant DPDP principles. It is not legally certified as DPDP-compliant.

## 2. Core AI/ML Components

### Component 1: Custom Indian PII Detection
- Transformer-based Named Entity Recognition.
- Regex-based detection.
- Microsoft Presidio.
- spaCy NER.
- Fine-tuned Indian PII detection model.

### Component 2: Context-Aware PII Classification
- Distinguishes personal information from ordinary identifiers.
- Uses surrounding textual context.
- Reduces false-positive detections.

### Component 3: Privacy Risk Prediction
- Predicts Low, Medium, High, and Critical risk.
- Uses detected entities, context, and exposure circumstances.
- Supports privacy policy decisions.

## 3. Application Architecture

1. Client Application
2. FastAPI Privacy Gateway
3. Authentication and Request Validation
4. PII Detection Engine
5. Entity Normalization
6. Context-Aware Classification
7. Privacy Risk Prediction
8. Privacy Policy Engine
9. Automated Masking Engine
10. Audit Logging
11. External AI API
12. Response Validation

## 4. Supporting Components

- PostgreSQL: Audit records and application metadata.
- SQLAlchemy: Database communication.
- React: Privacy monitoring dashboard.
- JWT: Authentication.
- Deletion Orchestrator: User-level data deletion across connected storage.
- AI Privacy Assistant: Optional LLM-based privacy explanations.

## 5. Security Principles

- Use synthetic personal data during development.
- Never send unmasked sensitive information to external AI APIs.
- Avoid storing raw PII in audit logs.
- Keep model training separate from inference.
- Apply authentication and authorization.
- Validate incoming and outgoing requests.
- Protect temporary sensitive mappings.
- Implement deletion verification and failure handling.

## 6. Development Environments

### Google Colab
- Synthetic dataset generation.
- Data preprocessing and annotation.
- Transformer fine-tuning.
- ML model training.
- Model evaluation.

### VS Code
- FastAPI development.
- Model integration.
- PostgreSQL.
- React frontend.
- Testing and deployment.

## 7. Technology Stack

Python, PyTorch, Hugging Face Transformers, GLiNER,
Presidio, spaCy, Scikit-learn, FastAPI, PostgreSQL,
SQLAlchemy, React, Tailwind CSS, Pytest and Render.
