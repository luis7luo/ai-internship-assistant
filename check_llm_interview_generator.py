from pprint import pprint

from llm_interview_generator import generate_interview_preparation


resume_text = """
Yutong Luo

Education:
Bachelor's degree in Data Science and Big Data Technology.

Skills:
Python, SQL, Excel, Git, Pandas and NumPy.

Project:
Hotel Booking Demand Analysis
- Cleaned hotel booking data using Python and Pandas.
- Performed exploratory data analysis.
- Built logistic regression and random forest models.
- Evaluated model performance and presented findings.
"""

job_description = """
Data Analyst Intern

We are looking for a Computer Science or Data Science student
to support our analytics team.

Responsibilities:
- Clean and analyze business datasets.
- Build dashboards and reports.
- Communicate findings to business stakeholders.

Requirements:
- Experience with Python, SQL and Excel.
- Familiarity with Power BI is preferred.
- Strong communication and problem-solving skills.
- Currently pursuing a bachelor's degree in a related field.
"""

result = generate_interview_preparation(
    resume_text,
    job_description,
)

pprint(result)