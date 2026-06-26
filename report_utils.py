from typing import Optional


def format_list_section(
    title: str,
    items: list[str],
) -> str:
    """Format a list as a numbered report section."""
    lines = [title, "-" * len(title)]

    if not items:
        lines.append("None")
    else:
        for index, item in enumerate(items, start=1):
            lines.append(f"{index}. {item}")

    return "\n".join(lines)


def build_application_report(
    analysis_result: dict,
    application_advice: Optional[dict] = None,
    cover_letter: Optional[dict] = None,
    interview_preparation: Optional[dict] = None,
) -> str:
    """Build a plain-text report from the available application results."""
    job_information = analysis_result["job_information"]

    report_sections = [
        "AI INTERNSHIP APPLICATION REPORT",
        "=" * 32,
        "",
        f'Job title: {job_information["job_title"] or "Not detected"}',
        f'Extraction method: {analysis_result["extraction_method"]}',
        f'Skill match score: {analysis_result["skill_match_score"]}%',
        "",
        format_list_section(
            "Skills Required by the Job",
            analysis_result["job_skills"],
        ),
        "",
        format_list_section(
            "Skills Found in the Resume",
            analysis_result["resume_skills"],
        ),
        "",
        format_list_section(
            "Matched Skills",
            analysis_result["matched_skills"],
        ),
        "",
        format_list_section(
            "Missing Skills",
            analysis_result["missing_skills"],
        ),
        "",
        format_list_section(
            "Education Requirements",
            job_information["education_requirements"],
        ),
        "",
        format_list_section(
            "Experience Requirements",
            job_information["experience_requirements"],
        ),
    ]

    if analysis_result["extraction_method"] == "llm":
        report_sections.extend(
            [
                "",
                format_list_section(
                    "Soft Skills",
                    job_information["soft_skills"],
                ),
                "",
                format_list_section(
                    "Responsibilities",
                    job_information["responsibilities"],
                ),
                "",
                format_list_section(
                    "Keywords",
                    job_information["keywords"],
                ),
            ]
        )

    if application_advice is not None:
        report_sections.extend(
            [
                "",
                "AI APPLICATION ADVICE",
                "=" * 21,
                "",
                format_list_section(
                    "Strengths",
                    application_advice["strengths"],
                ),
                "",
                format_list_section(
                    "Gaps",
                    application_advice["gaps"],
                ),
                "",
                format_list_section(
                    "Resume Suggestions",
                    application_advice["resume_suggestions"],
                ),
                "",
                format_list_section(
                    "Interview Focus",
                    application_advice["interview_focus"],
                ),
            ]
        )

    if cover_letter is not None:
        report_sections.extend(
            [
                "",
                "TAILORED COVER LETTER",
                "=" * 21,
                "",
                f'Subject: {cover_letter["subject"]}',
                "",
                cover_letter["greeting"],
                "",
                cover_letter["opening_paragraph"],
                "",
            ]
        )

        report_sections.extend(cover_letter["body_paragraphs"])

        report_sections.extend(
            [
                "",
                cover_letter["closing_paragraph"],
                "",
                cover_letter["sign_off"],
            ]
        )

    if interview_preparation is not None:
        report_sections.extend(
            [
                "",
                "INTERVIEW PREPARATION",
                "=" * 21,
                "",
                format_list_section(
                    "Technical Questions",
                    interview_preparation["technical_questions"],
                ),
                "",
                format_list_section(
                    "Behavioral Questions",
                    interview_preparation["behavioral_questions"],
                ),
                "",
                format_list_section(
                    "Project Questions",
                    interview_preparation["project_questions"],
                ),
                "",
                format_list_section(
                    "Gap Questions",
                    interview_preparation["gap_questions"],
                ),
                "",
                format_list_section(
                    "Preparation Tips",
                    interview_preparation["preparation_tips"],
                ),
            ]
        )

    return "\n".join(report_sections).strip() + "\n"