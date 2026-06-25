from pprint import pprint

from llm_job_extractor import extract_job_information_with_llm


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

result = extract_job_information_with_llm(job_description)

pprint(result)