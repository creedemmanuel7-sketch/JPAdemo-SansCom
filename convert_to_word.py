from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_course_doc():
    doc = Document()

    content =

    lines = content.split('\n')

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if line.startswith('# '):
            p = doc.add_heading(line.replace('# ', ''), 0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif line.startswith('## '):
            doc.add_heading(line.replace('## ', ''), 1)
        elif line.startswith('### '):
            doc.add_heading(line.replace('### ', ''), 2)
        elif line.startswith('📍'):
            doc.add_heading(line, 3)
        elif line == "---":
            doc.add_page_break()
        else:

            doc.add_paragraph(line)

    filename = "Cours_JPA_Demo.docx"
    doc.save(filename)
    print(f"✅ Le document '{filename}' a été créé avec succès !")

if __name__ == "__main__":
    create_course_doc()
