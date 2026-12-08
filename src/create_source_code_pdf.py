from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted, PageBreak
from reportlab.lib.units import inch
from reportlab.lib import colors

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "reports" / "Source_Code_Documentation.pdf"

SOURCE_FOLDERS = ["src", "sql"]

styles = getSampleStyleSheet()
story = []

story.append(Paragraph("Sales Performance Dashboard", styles["Title"]))
story.append(Spacer(1, 0.2 * inch))
story.append(Paragraph("Python and SQL Source Code Documentation", styles["Heading2"]))
story.append(Spacer(1, 0.3 * inch))

files = []

for folder in SOURCE_FOLDERS:
    folder_path = BASE_DIR / folder

    for extension in ["*.py", "*.sql"]:
        files.extend(folder_path.rglob(extension))

files = sorted(set(files))

if not files:
    raise FileNotFoundError("No Python or SQL files found in src and sql folders.")

for index, file_path in enumerate(files):
    relative_path = file_path.relative_to(BASE_DIR)

    story.append(Paragraph(str(relative_path), styles["Heading2"]))

    code = file_path.read_text(encoding="utf-8", errors="replace")

    story.append(
        Preformatted(
            code,
            styles["Code"],
            maxLineLength=100
        )
    )

    if index < len(files) - 1:
        story.append(PageBreak())

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

document = SimpleDocTemplate(
    str(OUTPUT_FILE),
    pagesize=A4,
    rightMargin=35,
    leftMargin=35,
    topMargin=40,
    bottomMargin=40
)

document.build(story)

print(f"PDF created successfully: {OUTPUT_FILE}")
print(f"Total source files included: {len(files)}")