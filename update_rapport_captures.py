"""Ajoute les legendes de tableaux, le tableau des membres et les captures d'ecran."""
from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).parent
DOC = ROOT / "Rapport" / "Rapport_Professeur_POO.docx"
BACKUP = ROOT / "Rapport" / "Rapport_Professeur_POO_avant_captures.docx"
CAPTURES = ROOT / "Rapport" / "captures"

TABLE_CAPTIONS = [
    "Tableau 1 — Annotations JPA essentielles utilisées dans le projet",
    "Tableau 2 — Architecture en couches de l'application JPA Demo",
    "Tableau 3 — Stack technique du projet",
    "Tableau 4 — Schéma relationnel généré par Hibernate",
    "Tableau 5 — URLs de démonstration de l'application",
]

MEMBRES = [
    ("1", "ADJIGNON Kokou Crédo Gérald", "Chef de groupe", "Introduction, conclusion, lancement application"),
    ("2", "AMEGNIGNON Dylan Ariel Folly Christ", "Membre", "Objectifs de l'exposé"),
    ("3", "KETI Kokou Elom Augustin", "Membre", "Rappels théoriques ORM et annotations JPA"),
    ("4", "KABLEGNON Abwe Grace Kokou", "Membre", "Relation Many-to-Many et entités"),
    ("5", "ISSA J. Rayan", "Membre", "Repository et requêtes JPQL"),
    ("6", "AMETOWOSSI Dioos", "Membre", "Couche Service et @Transactional"),
    ("7", "HEINDE Jean-Pierre Elom", "Membre", "Architecture et stack technique"),
    ("8", "LASSO Bérénice Erica", "Membre", "Démonstration web (contrôleurs)"),
    ("9", "À compléter", "Membre", "Console H2 et page requêtes JPQL"),
]

FIGURES = [
    ("01_liste_etudiants.png", "Figure 1 — Page liste des étudiants (/etudiants)"),
    ("02_detail_etudiant_inscriptions.png", "Figure 2 — Détail étudiant et gestion des inscriptions (/etudiants/1)"),
    ("03_liste_cours.png", "Figure 3 — Page gestion des cours (/cours)"),
    ("04_requetes_jpql.png", "Figure 4 — Page démonstration des requêtes JPQL (/etudiants/requetes)"),
    ("05_console_h2_connexion.png", "Figure 5 — Console H2 : paramètres de connexion à la base jpadb"),
]


def set_run_font(run, bold=False, italic=False, size=11):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic


def make_caption_paragraph(doc, text, italic=True, center=False):
    p = OxmlElement("w:p")
    pPr = OxmlElement("w:pPr")
    if center:
        jc = OxmlElement("w:jc")
        jc.set(qn("w:val"), "center")
        pPr.append(jc)
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:after"), "120")
    spacing.set(qn("w:before"), "120")
    pPr.append(spacing)
    p.append(pPr)

    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    if italic:
        i = OxmlElement("w:i")
        rPr.append(i)
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rPr.append(rFonts)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), "22")
    rPr.append(sz)
    r.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    r.append(t)
    p.append(r)
    return p


def insert_before(element, new_element):
    element.addprevious(new_element)


def already_has_captions(doc):
    return any(p.text.startswith("Tableau 1 —") for p in doc.paragraphs)


def add_table_captions(doc):
    tables = doc.tables
    body = doc.element.body
    tbl_elements = [child for child in body if child.tag == qn("w:tbl")]

    for i, (tbl_el, caption) in enumerate(zip(tbl_elements, TABLE_CAPTIONS)):
        prev = tbl_el.getprevious()
        if prev is not None and prev.tag == qn("w:p"):
            para = Paragraph(prev, doc)
            if para.text.strip().startswith("Tableau"):
                continue
        insert_before(tbl_el, make_caption_paragraph(doc, caption))


def add_members_table(doc):
    if any("ADJIGNON" in p.text for p in doc.paragraphs if "Tableau 6" in p.text or "Composition du groupe" in p.text):
        return

    for i, child in enumerate(doc.element.body):
        if child.tag == qn("w:p"):
            p = Paragraph(child, doc)
            if p.text.strip().startswith("CONCLUSION"):
                ref = child
                break
    else:
        return

    title = make_caption_paragraph(doc, "COMPOSITION DU GROUPE ET RÉPARTITION DES TÂCHES", italic=False)
    insert_before(ref, title)

    tbl = doc.add_table(rows=1, cols=4)
    tbl.style = "Table Grid"
    headers = ["N°", "Nom et prénom", "Rôle", "Partie présentée"]
    for j, h in enumerate(headers):
        tbl.rows[0].cells[j].text = h
        for r in tbl.rows[0].cells[j].paragraphs[0].runs:
            set_run_font(r, bold=True)
    for row in MEMBRES:
        cells = tbl.add_row().cells
        for j, val in enumerate(row):
            cells[j].text = val

    cap = make_caption_paragraph(doc, "Tableau 6 — Composition du Groupe 6 et répartition des rôles")
    tbl_el = tbl._tbl
    insert_before(ref, tbl_el)
    insert_before(tbl_el, cap)

    spacer = OxmlElement("w:p")
    insert_before(ref, spacer)


def add_figures_section(doc):
    if any(p.text.startswith("Figure 1 —") for p in doc.paragraphs):
        return

    for child in doc.element.body:
        if child.tag == qn("w:p"):
            p = Paragraph(child, doc)
            if p.text.strip().startswith("CONCLUSION"):
                ref = child
                break
    else:
        return

    heading = make_caption_paragraph(doc, "CAPTURES D'ÉCRAN DE L'APPLICATION", italic=False)
    insert_before(ref, heading)

    intro = make_caption_paragraph(
        doc,
        "Les captures ci-dessous illustrent l'interface web de JPA Demo exécutée en local (http://localhost:8080).",
        italic=False,
    )
    insert_before(ref, intro)

    for filename, caption in FIGURES:
        img_path = CAPTURES / filename
        if not img_path.exists():
            continue

        cap_p = make_caption_paragraph(doc, caption, center=True)
        insert_before(ref, cap_p)

        img_p = doc.add_paragraph()
        img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = img_p.add_run()
        run.add_picture(str(img_path), width=Cm(15.5))
        insert_before(ref, img_p._element)

        spacer = OxmlElement("w:p")
        insert_before(ref, spacer)


def main():
    if not DOC.exists():
        raise FileNotFoundError(DOC)

    import shutil
    shutil.copy2(DOC, BACKUP)

    doc = Document(DOC)
    if not already_has_captions(doc):
        add_table_captions(doc)
    add_members_table(doc)
    add_figures_section(doc)
    doc.save(DOC)
    print(f"Rapport mis a jour : {DOC}")
    print(f"Sauvegarde : {BACKUP}")


if __name__ == "__main__":
    main()
