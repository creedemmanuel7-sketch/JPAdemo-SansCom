"""Restaure le rapport tel que modifie par l'utilisateur (Groupe 6, version complete)."""
import json
import shutil
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

ROOT = Path(__file__).parent
OUT = ROOT / "Rapport" / "Rapport_Professeur_POO.docx"
BACKUP = ROOT / "Rapport" / "Rapport_Professeur_POO_version_utilisateur.docx"
SNAPSHOT = ROOT / "Rapport" / "_user_doc_snapshot.json"


def set_font(run, size=12, bold=False, italic=False, name="Times New Roman"):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic


def restore_from_backup():
    if not BACKUP.exists():
        raise FileNotFoundError(f"Sauvegarde introuvable : {BACKUP}")
    shutil.copy2(BACKUP, OUT)
    print(f"Document restaure depuis la sauvegarde : {OUT}")


def restore_from_snapshot():
    data = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    doc = Document()
    section = doc.sections[0]
    for margin in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(section, margin, Cm(2.5))

    cover_markers = (
        "MINISTÈRE",
        "RÉPUBLIQUE",
        "Travail",
        "ÉCOLE",
        "RAPPORT",
        "Groupe",
        "Matière",
        "Domaine",
        "Mention",
        "Spécialité",
        "THÈME",
        "LA PERSISTANCE",
        "(Java Persistence",
        "Rédigé par",
        "Superviseur",
        "ANNÉE",
    )
    numbered_member = lambda t: t[:2].isdigit() and ". " in t[:4]

    table_index = 0
    paragraphs = data["paragraphs"]
    tables = data["tables"]

    insert_table_after = {
        "3.2. Annotations JPA essentielles": 0,
        "4.1. Architecture en couches": 1,
        "4.2. Stack technique": 2,
        "5.1. Schéma relationnel généré": 3,
        "7.2. Accès à l'application": 4,
    }

    for item in paragraphs:
        text = item["text"]
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.line_spacing = 1.15

        if any(text.startswith(m) for m in cover_markers) or numbered_member(text):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif text == "SOMMAIRE" or (text and text[0].isdigit() and ". " in text[:4] and len(text) < 80):
            if text == "SOMMAIRE":
                run = p.add_run(text)
                set_font(run, size=14, bold=True)
            else:
                run = p.add_run(text)
                set_font(run)
        elif text.startswith(("Annexe ", "@", "List<", "Prérequis", "Données", "6 étudiants", "6 cours", "18 inscriptions")):
            run = p.add_run(text)
            set_font(run, size=10 if text.startswith("@") else 12, name="Courier New" if text.startswith("@") else "Times New Roman")
        elif text.startswith(("Comprendre", "Modéliser", "Implémenter", "Utiliser", "Appliquer", "Présenter", "CRUD", "Inscription", "Recherche", "Page ", "Console ", "Spring ", "Jakarta ", "Hibernate ", "Documentation ", "Méthodes", "Réduction", "Gestion", "Sécurisation", "Démonstration", "Perspectives")):
            p.style = "List Bullet"
            run = p.add_run(text)
            set_font(run)
        elif text.endswith(":") and len(text) < 60:
            run = p.add_run(text)
            set_font(run, size=13, bold=True)
        elif text[0].isdigit() and text[1] == "." and " " in text[2:5]:
            run = p.add_run(text)
            set_font(run, size=14, bold=True)
        else:
            run = p.add_run(text)
            set_font(run)

        if text.strip() in insert_table_after and table_index < len(tables):
            table = doc.add_table(rows=len(tables[table_index]), cols=len(tables[table_index][0]))
            table.style = "Table Grid"
            for ri, row in enumerate(tables[table_index]):
                for ci, val in enumerate(row):
                    table.rows[ri].cells[ci].text = val
            doc.add_paragraph()
            table_index += 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(f"Document reconstruit depuis le snapshot : {OUT}")


if __name__ == "__main__":
    restore_from_backup()
