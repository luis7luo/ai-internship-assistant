# AI Internship Application Assistant

An AI-powered Streamlit application that helps students evaluate and improve internship applications by comparing a resume with a job description.

The application combines rule-based text processing, large language model analysis, structured output, PDF generation, and SQLite history storage.

## Features

- Upload a resume in TXT, DOCX, or PDF format
- Paste resume text manually
- Paste an internship job description
- Choose between rule-based and LLM-based job extraction
- Extract:
  - Job title
  - Technical skills
  - Soft skills
  - Responsibilities
  - Education requirements
  - Experience requirements
  - Important keywords
- Calculate a resume-to-job skill match score
- Identify matched and missing skills
- Generate personalized resume improvement advice
- Generate a tailored cover letter
- Generate technical, behavioral, project, and gap interview questions
- Export results as TXT or PDF
- Save application analyses in a local SQLite database
- Load and delete previous analysis records

## Technology Stack

- Python
- Streamlit
- OpenAI API
- Pydantic
- SQLite
- ReportLab
- pypdf
- python-docx
- Git

## Project Structure

```text
ai-internship-assistant/
├── app.py
├── analysis.py
├── database.py
├── file_utils.py
├── history_components.py
├── job_extractor.py
├── llm_client.py
├── llm_cover_letter.py
├── llm_interview_generator.py
├── llm_job_extractor.py
├── llm_resume_advisor.py
├── pdf_utils.py
├── report_utils.py
├── session_utils.py
├── skills.py
├── ui_components.py
├── requirements.txt
├── .env.example
├── .gitignore
└── test_*.py
```

## Application Workflow

```text
Resume + Job Description
        ↓
Job Information Extraction
        ↓
Resume Skill Detection
        ↓
Skill Matching and Scoring
        ↓
AI Application Advice
        ↓
Cover Letter and Interview Preparation
        ↓
TXT / PDF Export
        ↓
SQLite History Storage
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/luis7luo/ai-internship-assistant
cd ai-internship-assistant
```

### 2. Create a virtual environment

Using Conda:

```bash
conda create -n internship-assistant python=3.11
conda activate internship-assistant
```

Alternatively, using Python `venv`:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example environment file:

```bash
cp .env.example .env
```

Add your OpenAI API key and model configuration to `.env`:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=your_model_name_here
```

Do not commit the `.env` file.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local Streamlit address shown in the terminal.

## Running Tests

Run the test files individually:

```bash
python test_skills.py
python test_job_extractor.py
python test_analysis.py
python test_file_utils.py
python test_llm_client.py
python test_report_utils.py
python test_pdf_utils.py
python test_database.py
python test_session_utils.py
python test_history_components.py
```

The LLM integration tests may require a valid API key and may use API credits.

## Data and Privacy

The application may process personal resume information and job descriptions.

The following files are excluded from Git:

- `.env`
- Local resume files
- SQLite database files
- Generated private application data

Application history is stored locally in:

```text
application_history.db
```

Users should avoid committing this database because it may contain resumes, job descriptions, cover letters, and other personal information.

## Rule-Based and LLM Modes

### Rule-Based Mode

- Runs locally
- Does not use API credits
- Detects skills from a predefined skill list
- Produces basic job and resume matching results

### LLM Mode

- Requires an OpenAI API key
- Extracts more detailed job information
- Generates application advice
- Supports tailored cover letters
- Supports interview preparation

## Current Limitations

- Skill matching mainly checks whether recognized skill terms appear in the text
- The system does not verify whether every resume claim is accurate
- LLM responses may vary between runs
- PDF output is primarily designed for English text
- The application currently runs locally and does not include user authentication
- SQLite history is stored only on the local device

## Future Improvements

- Resume and application version comparison
- Editable cover letter and interview responses
- More advanced semantic skill matching
- Better Chinese and multilingual PDF support
- User authentication
- Cloud deployment
- Automated testing with pytest
- Usage and API-cost tracking

## Responsible Use

Generated suggestions should be reviewed before being used in a real application.

The application is designed to improve the presentation of genuine experience. It should not be used to invent qualifications, projects, skills, or employment history.

## Author

Luis