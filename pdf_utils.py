from html import escape
from io import BytesIO
from typing import Optional

from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    ParagraphStyle,
    getSampleStyleSheet,
)
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import (
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)


def normalize_pdf_text(value: object) -> str:
    """Convert a value into PDF-safe text."""
    text = str(value)

    replacements = {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u2022": "-",
        "\u00a0": " ",
    }

    for original, replacement in replacements.items():
        text = text.replace(original, replacement)

    return text


def paragraph_text(value: object) -> str:
    """Escape text for use inside a ReportLab Paragraph."""
    normalized_text = normalize_pdf_text(value)
    escaped_text = escape(normalized_text)

    return escaped_text.replace("\n", "<br/>")


def create_pdf_styles() -> dict:
    """Create the paragraph styles used by the PDF report."""
    styles = getSampleStyleSheet()

    return {
        "title": ParagraphStyle(
            name="ApplicationReportTitle",
            parent=styles["Title"],
            alignment=TA_CENTER,
            fontName="Helvetica-Bold",
            fontSize=18,
            leading=22,
            spaceAfter=16,
        ),
        "section": ParagraphStyle(
            name="ApplicationReportSection",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=14,
            leading=18,
            spaceBefore=12,
            spaceAfter=8,
        ),
        "subsection": ParagraphStyle(
            name="ApplicationReportSubsection",
            parent=styles["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=14,
            spaceBefore=8,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            name="ApplicationReportBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            spaceAfter=7,
        ),
        "small": ParagraphStyle(
            name="ApplicationReportSmall",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=12,
            spaceAfter=5,
        ),
    }


def add_list_section(
    story: list,
    title: str,
    items: list[str],
    styles: dict,
) -> None:
    """Add a titled bullet-list section to the PDF story."""
    story.append(
        Paragraph(
            paragraph_text(title),
            styles["subsection"],
        )
    )

    if not items:
        story.append(
            Paragraph(
                "None",
                styles["body"],
            )
        )
        return

    list_items = [
        ListItem(
            Paragraph(
                paragraph_text(item),
                styles["body"],
            ),
            leftIndent=10,
        )
        for item in items
    ]

    story.append(
        ListFlowable(
            list_items,
            bulletType="bullet",
            leftIndent=18,
            bulletFontName="Helvetica",
            bulletFontSize=7,
        )
    )

    story.append(Spacer(1, 4))


def draw_page_number(
    canvas: Canvas,
    document: SimpleDocTemplate,
) -> None:
    """Draw a page number at the bottom of each PDF page."""
    canvas.saveState()

    page_number = canvas.getPageNumber()
    page_width, _ = A4

    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(
        page_width - 18 * mm,
        12 * mm,
        f"Page {page_number}",
    )

    canvas.restoreState()


def build_application_pdf(
    analysis_result: dict,
    application_advice: Optional[dict] = None,
    cover_letter: Optional[dict] = None,
    interview_preparation: Optional[dict] = None,
) -> bytes:
    """Build a formatted application report and return PDF bytes."""
    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=20 * mm,
        title="AI Internship Application Report",
        author="AI Internship Application Assistant",
    )

    styles = create_pdf_styles()
    story = []

    job_information = analysis_result["job_information"]

    story.append(
        Paragraph(
            "AI Internship Application Report",
            styles["title"],
        )
    )

    story.append(
        Paragraph(
            (
                "<b>Job title:</b> "
                f'{paragraph_text(job_information["job_title"] or "Not detected")}'
            ),
            styles["body"],
        )
    )

    story.append(
        Paragraph(
            (
                "<b>Extraction method:</b> "
                f'{paragraph_text(analysis_result["extraction_method"])}'
            ),
            styles["body"],
        )
    )

    story.append(
        Paragraph(
            (
                "<b>Skill match score:</b> "
                f'{analysis_result["skill_match_score"]}%'
            ),
            styles["body"],
        )
    )

    story.append(
        Paragraph(
            "Job and Skill Analysis",
            styles["section"],
        )
    )

    add_list_section(
        story,
        "Skills Required by the Job",
        analysis_result["job_skills"],
        styles,
    )

    add_list_section(
        story,
        "Skills Found in the Resume",
        analysis_result["resume_skills"],
        styles,
    )

    add_list_section(
        story,
        "Matched Skills",
        analysis_result["matched_skills"],
        styles,
    )

    add_list_section(
        story,
        "Missing Skills",
        analysis_result["missing_skills"],
        styles,
    )

    add_list_section(
        story,
        "Education Requirements",
        job_information["education_requirements"],
        styles,
    )

    add_list_section(
        story,
        "Experience Requirements",
        job_information["experience_requirements"],
        styles,
    )

    if analysis_result["extraction_method"] == "llm":
        add_list_section(
            story,
            "Soft Skills",
            job_information["soft_skills"],
            styles,
        )

        add_list_section(
            story,
            "Responsibilities",
            job_information["responsibilities"],
            styles,
        )

        add_list_section(
            story,
            "Keywords",
            job_information["keywords"],
            styles,
        )

    if application_advice is not None:
        story.append(PageBreak())

        story.append(
            Paragraph(
                "AI Application Advice",
                styles["section"],
            )
        )

        add_list_section(
            story,
            "Strengths",
            application_advice["strengths"],
            styles,
        )

        add_list_section(
            story,
            "Gaps",
            application_advice["gaps"],
            styles,
        )

        add_list_section(
            story,
            "Resume Suggestions",
            application_advice["resume_suggestions"],
            styles,
        )

        add_list_section(
            story,
            "Interview Focus",
            application_advice["interview_focus"],
            styles,
        )

    if cover_letter is not None:
        story.append(PageBreak())

        story.append(
            Paragraph(
                "Tailored Cover Letter",
                styles["section"],
            )
        )

        story.append(
            Paragraph(
                (
                    "<b>Subject:</b> "
                    f'{paragraph_text(cover_letter["subject"])}'
                ),
                styles["body"],
            )
        )

        story.append(
            Paragraph(
                paragraph_text(cover_letter["greeting"]),
                styles["body"],
            )
        )

        story.append(
            Paragraph(
                paragraph_text(
                    cover_letter["opening_paragraph"]
                ),
                styles["body"],
            )
        )

        for body_paragraph in cover_letter["body_paragraphs"]:
            story.append(
                Paragraph(
                    paragraph_text(body_paragraph),
                    styles["body"],
                )
            )

        story.append(
            Paragraph(
                paragraph_text(
                    cover_letter["closing_paragraph"]
                ),
                styles["body"],
            )
        )

        story.append(
            Paragraph(
                paragraph_text(cover_letter["sign_off"]),
                styles["body"],
            )
        )

    if interview_preparation is not None:
        story.append(PageBreak())

        story.append(
            Paragraph(
                "Interview Preparation",
                styles["section"],
            )
        )

        add_list_section(
            story,
            "Technical Questions",
            interview_preparation["technical_questions"],
            styles,
        )

        add_list_section(
            story,
            "Behavioral Questions",
            interview_preparation["behavioral_questions"],
            styles,
        )

        add_list_section(
            story,
            "Project Questions",
            interview_preparation["project_questions"],
            styles,
        )

        add_list_section(
            story,
            "Gap Questions",
            interview_preparation["gap_questions"],
            styles,
        )

        add_list_section(
            story,
            "Preparation Tips",
            interview_preparation["preparation_tips"],
            styles,
        )

    document.build(
        story,
        onFirstPage=draw_page_number,
        onLaterPages=draw_page_number,
    )

    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes