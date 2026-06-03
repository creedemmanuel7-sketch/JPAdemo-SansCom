"""Genere le guide detaille d'exposition pour le Groupe 6."""
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = Path(__file__).parent / "Rapport" / "Guide_Exposition_Groupe6.docx"
FONT = "Times New Roman"


def font(run, size=12, bold=False, italic=False, color=None, name=FONT):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color


def para(doc, text="", bold=False, size=12, align=None, after=8, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.15
    if align:
        p.alignment = align
    if text:
        r = p.add_run(text)
        font(r, size=size, bold=bold, italic=italic)
    return p


def h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run(text)
    font(r, size=16, bold=True, color=RGBColor(0x1F, 0x4E, 0x79))
    return p


def h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    font(r, size=13, bold=True)
    return p


def h3(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    font(r, size=12, bold=True)
    p.paragraph_format.space_after = Pt(4)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text)
    font(r)


def quote(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(text)
    font(r, italic=True, size=11)


def table(doc, headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    for i, h in enumerate(headers):
        t.rows[0].cells[i].text = h
        for r in t.rows[0].cells[i].paragraphs[0].runs:
            font(r, bold=True, size=10)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = v
    doc.add_paragraph()


def page_break(doc):
    doc.add_page_break()


def build():
    doc = Document()
    for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(doc.sections[0], m, Cm(2.5))
    doc.styles["Normal"].font.name = FONT
    doc.styles["Normal"].font.size = Pt(12)

    para(doc, "GUIDE COMPLET D'EXPOSITION — GROUPE 6", bold=True, size=20, align=WD_ALIGN_PARAGRAPH.CENTER, after=4)
    para(doc, "JPA Demo — Persistance des objets avec Spring Boot", size=13, align=WD_ALIGN_PARAGRAPH.CENTER, after=4)
    para(doc, "POO Applications — Année 2025-2026", align=WD_ALIGN_PARAGRAPH.CENTER, after=16)
    para(doc, "Document prêt à l'emploi : scripts oraux, maîtrise technique, répartition, questions du professeur.", italic=True, after=12)

    # ========== PARTIE A - VUE D'ENSEMBLE ==========
    h1(doc, "PARTIE A — Ce que TOUT le groupe doit maîtriser")
    body_intro = (
        "Avant l'exposé, chaque membre doit comprendre le fil conducteur du projet, même s'il ne présente qu'une partie. "
        "Le professeur peut poser une question à n'importe qui."
    )
    para(doc, body_intro)

    h2(doc, "A.1. Le message central (à répéter ensemble)")
    quote(
        doc,
        "« En Java POO, nos objets vivent en RAM et disparaissent à l'arrêt du programme. JPA (via Hibernate) traduit "
        "automatiquement nos classes Java en tables SQL. Notre application JPA Demo prouve cela avec la gestion "
        "d'étudiants et de cours, y compris une relation plusieurs-à-plusieurs (inscriptions). »"
    )

    h2(doc, "A.2. Vocabulaire obligatoire (tout le monde)")
    vocab = [
        ("POO", "Programmation Orientée Objet : classes, objets, encapsulation."),
        ("Persistance", "Sauvegarder les données de façon durable (sur disque / en base)."),
        ("ORM", "Object-Relational Mapping : pont entre objets Java et tables SQL."),
        ("JPA", "Norme Java pour la persistance ; Hibernate est l'implémentation utilisée."),
        ("@Entity", "Une classe Java devient une table SQL."),
        ("@Id", "Clé primaire de la table."),
        ("@ManyToMany", "Relation N-N : un étudiant suit plusieurs cours, un cours a plusieurs étudiants."),
        ("Repository", "Interface qui génère le SQL automatiquement (Spring Data JPA)."),
        ("@Transactional", "Sécurité : tout réussit ou tout est annulé (ROLLBACK)."),
        ("JPQL", "Requêtes écrites sur les objets Java, pas sur les tables SQL."),
        ("H2", "Base de données en mémoire pour la démonstration (pas d'installation)."),
        ("MVC", "Modèle (Entity) — Vue (HTML) — Contrôleur (routes web)."),
    ]
    table(doc, ["Terme", "Définition simple"], vocab)

    h2(doc, "A.3. Architecture à dessiner de mémoire (schéma oral)")
    quote(
        doc,
        "Navigateur → Contrôleur (@Controller) → Service (@Service, @Transactional) → Repository (JpaRepository) "
        "→ Hibernate/JPA → Base H2 (tables etudiants, cours, inscriptions)"
    )
    bullet(doc, "Le Contrôleur ne parle JAMAIS directement à la base.")
    bullet(doc, "Le Service contient la logique métier (ex : inscrire un étudiant).")
    bullet(doc, "Le Repository ne contient presque pas de code : Spring génère le SQL.")

    h2(doc, "A.4. Les 3 tables SQL à connaître")
    table(
        doc,
        ["Table", "Rôle", "Créée par"],
        [
            ["etudiants", "Stocke nom, prénom, email, âge, filière", "@Entity Etudiant"],
            ["cours", "Stocke intitulé et crédits", "@Entity Cours"],
            ["inscriptions", "Table de jointure (etudiant_id, cours_id)", "@ManyToMany @JoinTable"],
        ],
    )

    h2(doc, "A.5. URLs à connaître par cœur")
    table(
        doc,
        ["URL", "Utilité"],
        [
            ["http://localhost:8080/etudiants", "Liste et CRUD étudiants"],
            ["http://localhost:8080/cours", "Liste et CRUD cours"],
            ["http://localhost:8080/etudiants/requetes", "Démo requêtes JPQL"],
            ["http://localhost:8080/h2-console", "Voir les tables SQL en direct"],
        ],
    )
    para(doc, "Connexion H2 : JDBC URL = jdbc:h2:mem:jpadb | User = sa | Password = (vide)")

    h2(doc, "A.6. Lancer l'application (tout le monde doit savoir)")
    bullet(doc, "Ouvrir le projet jpademo-sans-commentaires dans l'IDE.")
    bullet(doc, "Lancer JpaDemoApplication.java (bouton Run) OU : mvn spring-boot:run")
    bullet(doc, "Attendre le message « Application JPA Demo démarrée » dans la console.")
    bullet(doc, "Ouvrir le navigateur sur http://localhost:8080")

    page_break(doc)

    # ========== PARTIE B - REPARTITION ==========
    h1(doc, "PARTIE B — Répartition des 8 membres (+ 9e si présent)")
    table(
        doc,
        ["Ordre", "Membre", "Durée", "Section", "Fichier principal", "Phrase d'accroche"],
        [
            ["1", "ADJIGNON (Chef)", "3-4 min", "Intro + Conclusion", "JpaDemoApplication.java", "« Bonjour, nous allons vous montrer comment JPA résout le problème de la persistance en POO. »"],
            ["2", "AMEGNIGNON", "2 min", "Objectifs §2", "—", "« Notre exposé poursuit six objectifs précis… »"],
            ["3", "KETI", "2-3 min", "Théorie ORM §3", "Etudiant.java (début)", "« Le problème, c'est que Java et SQL ne parlent pas le même langage. »"],
            ["4", "HEINDE", "2-3 min", "Architecture §4", "pom.xml, application.properties", "« Notre application suit une architecture en couches MVC. »"],
            ["5", "KABLEGNON", "3 min", "Many-to-Many §5", "Etudiant.java + Cours.java", "« Voici le cœur technique : la relation plusieurs-à-plusieurs. »"],
            ["6", "ISSA", "2-3 min", "Repository §6.2", "EtudiantRepository.java", "« Spring Data génère le SQL à partir du nom des méthodes. »"],
            ["7", "AMETOWOSSI", "2-3 min", "Service §6.3", "EtudiantService.java", "« La couche Service sécurise les opérations avec @Transactional. »"],
            ["8", "LASSO", "3 min", "Démo web §7", "EtudiantController, CoursController", "« Je vous montre l'application en action dans le navigateur. »"],
            ["9", "À désigner", "3 min", "H2 + requêtes", "Page /etudiants/requetes", "« Voici la preuve SQL : les tables générées par Hibernate. »"],
        ],
    )

    page_break(doc)

    # ========== PARTIE C - CHEF DE GROUPE ==========
    h1(doc, "PARTIE C — FICHE PERSONNELLE : ADJIGNON KOKOU CRÉDO GÉRALD (Chef de groupe)")
    para(doc, "Cette section est pour TOI. Lis-la plusieurs fois. Entraîne-toi à voix haute.", bold=True)

    h2(doc, "C.1. Ton rôle de chef de groupe")
    bullet(doc, "Ouvrir et fermer l'exposé (accueil + conclusion).")
    bullet(doc, "Lancer l'application AVANT de commencer (ou juste après l'intro).")
    bullet(doc, "Annoncer chaque intervenant : « Je passe la parole à [Prénom] qui va nous parler de… »")
    bullet(doc, "Relancer si quelqu'un bloque : « Pour résumer ce qu'a dit X… »")
    bullet(doc, "Répondre aux questions générales si le prof interroge le groupe.")
    bullet(doc, "Vérifier que tout le monde a testé sa partie la veille.")

    h2(doc, "C.2. Ce que TU dois maîtriser (technique)")
    h3(doc, "Fichier principal : JpaDemoApplication.java")
    bullet(doc, "@SpringBootApplication : démarre Spring Boot + scanne les packages (controller, service, entity…).")
    bullet(doc, "main() : point d'entrée Java ; SpringApplication.run() lance le serveur Tomcat sur le port 8080.")
    bullet(doc, "@Bean CommandLineRunner : code exécuté automatiquement APRÈS le démarrage.")
    bullet(doc, "initData() : crée 6 cours, 6 étudiants, 18 inscriptions via service.sauvegarder() et service.inscrire().")
    bullet(doc, "Pourquoi c'est utile : la démo n'est pas vide ; le prof voit des données dès l'ouverture du site.")

    h3(doc, "Tu dois aussi connaître (vue d'ensemble)")
    bullet(doc, "Le flux MVC complet (sans entrer dans le détail de chaque couche — les autres le font).")
    bullet(doc, "Les 3 tables : etudiants, cours, inscriptions.")
    bullet(doc, "Le problème POO vs SQL (intro) et la solution JPA (conclusion).")
    bullet(doc, "Comment lancer l'app et les URLs principales.")

    h2(doc, "C.3. INTRODUCTION — Script prêt à lire (3 à 4 minutes)")
    quote(doc, "« Bonjour Monsieur [nom du professeur], chers camarades.")
    quote(doc, "Nous sommes le Groupe 6. Notre exposé porte sur la persistance des objets avec JPA — Java Persistence API — dans le cadre du module POO Applications.")
    quote(doc, "Le problème que nous avons étudié est simple mais fondamental : en Programmation Orientée Objet, quand nous créons des objets en Java — par exemple un objet Etudiant ou Cours — ces objets existent uniquement en mémoire vive. Dès que nous fermons le programme, tout disparaît.")
    quote(doc, "Pour conserver les données durablement, nous utilisons une base de données relationnelle avec des tables SQL. Mais le code Java est orienté objet, et SQL est orienté tables. Faire le lien à la main avec JDBC demande beaucoup de code répétitif : connexion, requêtes INSERT, UPDATE, mapping ligne par ligne…")
    quote(doc, "C'est là qu'intervient JPA et son implémentation Hibernate. JPA agit comme un traducteur : nous annotons nos classes Java avec @Entity, @Id, @ManyToMany, et le framework génère automatiquement les tables et les requêtes SQL.")
    quote(doc, "Notre projet s'appelle JPA Demo. C'est une application web Spring Boot qui gère des étudiants et leurs inscriptions à des cours universitaires. Elle démontre le CRUD complet, une relation plusieurs-à-plusieurs, des requêtes JPQL et les transactions.")
    quote(doc, "Je vais maintenant lancer l'application pour que vous puissiez suivre la démonstration sur le navigateur. »")
    para(doc, "[ACTION : Lancer JpaDemoApplication — montrer la console avec le message de succès et l'URL http://localhost:8080]")
    quote(doc, "« L'application est prête. Je passe la parole à AMEGNIGNON qui va présenter nos objectifs. »")

    h2(doc, "C.4. Transitions à utiliser (entre chaque membre)")
    transitions = [
        "« Merci [Prénom]. Maintenant, [Prénom suivant] va nous expliquer [sujet]. »",
        "« Nous avons vu [X]. Passons maintenant à [Y] avec [Prénom]. »",
        "« Pour résumer : [1 phrase]. [Prénom], à toi. »",
    ]
    for t in transitions:
        bullet(doc, t)

    h2(doc, "C.5. CONCLUSION — Script prêt à lire (2 à 3 minutes)")
    quote(doc, "« Pour conclure notre exposé,")
    quote(doc, "Notre projet JPA Demo démontre concrètement que la persistance objet en Java ne nécessite plus d'écrire du SQL manuel pour chaque opération. Grâce aux annotations JPA, à Spring Data JPA et à Hibernate, nous avons pu :")
    quote(doc, "— Transformer nos classes Etudiant et Cours en tables SQL automatiquement ;")
    quote(doc, "— Gérer une relation plusieurs-à-plusieurs avec une table de jointure inscriptions, sans code SQL complexe ;")
    quote(doc, "— Utiliser des repositories qui génèrent les requêtes à partir du nom des méthodes ;")
    quote(doc, "— Sécuriser les écritures avec @Transactional ;")
    quote(doc, "— Proposer une interface web fonctionnelle pour tout démontrer en direct.")
    quote(doc, "Les apports pour nous en tant qu'étudiants en POO sont clairs : le code reste orienté objet, lisible et maintenable. Nous nous concentrons sur la logique métier — inscrire un étudiant, vérifier un email — et le framework s'occupe de la base de données.")
    quote(doc, "Les difficultés que nous avons rencontrées — synchronisation bidirectionnelle du Many-to-Many, suppression avec contraintes de clés étrangères — nous ont obligés à comprendre en profondeur le comportement de JPA, ce qui est précisément l'objectif pédagogique de cet exposé.")
    quote(doc, "Nous remercions Monsieur [superviseur] pour son encadrement, ainsi que nos camarades pour leur attention.")
    quote(doc, "Nous sommes disponibles pour vos questions. Merci. »")

    h2(doc, "C.6. Questions que le professeur peut te poser (TOI, chef)")
    qa_chef = [
        ("Pourquoi JPA et pas JDBC direct ?", "JDBC oblige à écrire tout le SQL à la main. JPA abstrait cela : moins de code, moins d'erreurs, code 100 % orienté objet."),
        ("Qu'est-ce que Hibernate ?", "C'est l'implémentation concrète de la norme JPA. C'est lui qui génère le SQL et crée les tables."),
        ("Pourquoi H2 et pas MySQL ?", "H2 tourne en mémoire, sans installation. Idéal pour une démo : base vierge à chaque lancement (create-drop)."),
        ("Qui a fait quoi dans le groupe ?", "Nous avons réparti par couches : entités, repositories, service, contrôleurs. Chacun maîtrise sa partie (voir répartition Partie B)."),
        ("Comment les données de test sont créées ?", "Dans JpaDemoApplication, le CommandLineRunner initData() appelle le service au démarrage pour insérer 6 étudiants, 6 cours et 18 inscriptions."),
        ("C'est quoi @SpringBootApplication ?", "Raccourci qui active la configuration auto, le scan des composants et le serveur web intégré."),
    ]
    table(doc, ["Question probable", "Ta réponse"], qa_chef)

    h2(doc, "C.7. Check-list du chef — La veille et le jour J")
    checklist = [
        "Réunion WhatsApp / groupe : chacun confirme qu'il a testé sa partie.",
        "Vérifier que le rapport Word est complet (logo, noms, Groupe 6).",
        "Tester le lancement sur le PC qui sera utilisé en salle (JDK 17, Maven ou IDE).",
        "Prévoir un plan B : captures d'écran si la connexion internet ou le port 8080 pose problème.",
        "Arriver 10 min avant pour lancer l'app et ouvrir les onglets (étudiants, cours, H2, requêtes).",
        "Avoir ce document imprimé ou sur téléphone.",
    ]
    for item in checklist:
        bullet(doc, item)

    page_break(doc)

    # ========== PARTIE D - FICHES MEMBRES ==========
    h1(doc, "PARTIE D — Fiches détaillées par membre")

    members = [
        {
            "name": "AMEGNIGNON Dylan Ariel Folly Christ",
            "section": "§2 Objectifs de l'exposé",
            "file": "Rapport section 2",
            "master": [
                "Les 6 objectifs : comprendre JPA/ORM, modéliser @Entity, ManyToMany, Spring Data, @Transactional, app démo.",
                "Chaque objectif = 1 phrase + 1 exemple concret du projet.",
            ],
            "script": [
                "« Notre exposé poursuit six objectifs pédagogiques.",
                "Premier : comprendre le rôle de JPA comme pont entre Java et SQL.",
                "Deuxième : modéliser des entités avec @Entity et les contraintes de validation.",
                "Troisième : implémenter une relation plusieurs-à-plusieurs entre Etudiant et Cours.",
                "Quatrième : utiliser Spring Data JPA pour le CRUD et les requêtes JPQL.",
                "Cinquième : appliquer @Transactional pour garantir l'intégrité des données.",
                "Sixième : présenter une application web fonctionnelle, que vous verrez tout à l'heure.",
                "Je passe la parole à KETI pour la partie théorique. »",
            ],
            "demo": "Aucune démo code. Lire calmement la liste.",
            "qa": [
                ("Pourquoi la validation @Email ?", "Pour empêcher des données invalides avant même d'atteindre la base."),
            ],
        },
        {
            "name": "KETI Kokou Elom Augustin",
            "section": "§3 Rappels théoriques — ORM et annotations",
            "file": "Etudiant.java (lignes @Entity à @Max)",
            "master": [
                "@Entity, @Table(name=\"etudiants\"), @Id, @GeneratedValue(IDENTITY).",
                "@Column(nullable, unique, length), @NotBlank, @Email, @Min, @Max.",
                "Différence : validation Java (avant SQL) vs contrainte SQL (en base).",
            ],
            "script": [
                "« Le problème central est le décalage objet-relationnel.",
                "L'ORM traduit nos objets en tables. JPA est la norme, Hibernate l'outil.",
                "Dans Etudiant.java, @Entity dit à Hibernate : crée une table etudiants.",
                "@Id et @GeneratedValue définissent la clé primaire auto-incrémentée.",
                "@NotBlank et @Email valident les données côté Java avant l'enregistrement.",
                "@Column(unique=true) sur l'email empêche deux étudiants avec le même email en base.",
                "HEINDE va maintenant nous présenter l'architecture complète. »",
            ],
            "demo": "Ouvrir Etudiant.java dans l'IDE, montrer les annotations une par une.",
            "qa": [
                ("C'est quoi GenerationType.IDENTITY ?", "La base génère elle-même l'id suivant (1, 2, 3…)."),
                ("Pourquoi un constructeur vide ?", "Obligatoire pour JPA : Hibernate crée l'objet vide puis remplit les champs."),
            ],
        },
        {
            "name": "HEINDE Jean-Pierre Elom",
            "section": "§4 Architecture et stack technique",
            "file": "pom.xml, application.properties",
            "master": [
                "MVC : Controller → Service → Repository → BDD.",
                "pom.xml : spring-boot-starter-web, data-jpa, thymeleaf, h2, validation.",
                "application.properties : jdbc:h2:mem:jpadb, ddl-auto=create-drop, show-sql=true.",
            ],
            "script": [
                "« Notre application suit le modèle MVC enrichi d'une couche Service.",
                "Le Contrôleur reçoit les clics web. Le Service contient la logique métier.",
                "Le Repository accède aux données. La Vue, ce sont nos pages Thymeleaf.",
                "Dans pom.xml, Spring Boot regroupe toutes les dépendances : web, JPA, H2.",
                "Dans application.properties, on configure H2 en mémoire et on active show-sql pour voir le SQL généré dans la console.",
                "KABLEGNON va présenter le défi technique : la relation Many-to-Many. »",
            ],
            "demo": "Montrer pom.xml (dépendances) et application.properties (3-4 lignes clés).",
            "qa": [
                ("C'est quoi create-drop ?", "Hibernate crée les tables au démarrage et les supprime à l'arrêt."),
                ("Pourquoi une couche Service ?", "Pour ne pas mettre la logique métier dans le contrôleur ni dans le repository."),
            ],
        },
        {
            "name": "KABLEGNON Abwe Grace Kokou",
            "section": "§5 Many-to-Many (PARTIE LA PLUS IMPORTANTE)",
            "file": "Etudiant.java + Cours.java",
            "master": [
                "@ManyToMany, @JoinTable(name=inscriptions), fetch=LAZY, cascade PERSIST/MERGE.",
                "Cours.java : mappedBy=\"cours\" (côté inverse, pas de double table).",
                "ajouterCours() / retirerCours() : synchronisation des deux listes.",
            ],
            "script": [
                "« Voici le cœur technique de notre exposé : la relation plusieurs-à-plusieurs.",
                "Un étudiant suit plusieurs cours. Un cours accueille plusieurs étudiants.",
                "En SQL pur, il faudrait une 3e table de jointure. JPA la crée avec @JoinTable.",
                "Dans Etudiant.java : @ManyToMany et @JoinTable(name=\"inscriptions\").",
                "Dans Cours.java : mappedBy=\"cours\" car Etudiant est le propriétaire de la relation.",
                "Les méthodes ajouterCours() mettent à jour les deux listes en même temps.",
                "Je montre sur le site : page détail d'un étudiant, inscription à un cours. »",
            ],
            "demo": "Navigateur : /etudiants/1 → inscrire à un cours → montrer que ça marche.",
            "qa": [
                ("C'est quoi LAZY ?", "Les cours ne sont chargés que quand on appelle getCours(), pas avant."),
                ("Pourquoi mappedBy ?", "Pour éviter que Hibernate crée deux tables de jointure."),
                ("C'est quoi la table inscriptions ?", "Elle contient juste etudiant_id et cours_id, les liens N-N."),
            ],
        },
        {
            "name": "ISSA J. Rayan",
            "section": "§6.2 Repository et JPQL",
            "file": "EtudiantRepository.java",
            "master": [
                "extends JpaRepository<Etudiant, Long> → save, findAll, deleteById gratuits.",
                "findByFiliere, findByAgeGreaterThan → SQL généré par le nom.",
                "@Query JPQL : JOIN e.cours, GROUP BY filière.",
            ],
            "script": [
                "« Le Repository est une interface sans implémentation : Spring génère le code SQL.",
                "findByFiliere devient SELECT … WHERE filiere = ?",
                "findByNomContainingIgnoreCase utilise LIKE pour la recherche.",
                "Pour les cas complexes, @Query en JPQL : on manipule des objets, pas des tables.",
                "Exemple : SELECT e FROM Etudiant e JOIN e.cours c WHERE c.id = :coursId",
                "Hibernate traverse automatiquement la table inscriptions grâce au ManyToMany.",
                "AMETOWOSSI va expliquer la couche Service et les transactions. »",
            ],
            "demo": "Ouvrir EtudiantRepository.java + page /etudiants/requetes (si membre 9 pas là).",
            "qa": [
                ("C'est quoi JPQL vs SQL ?", "JPQL parle aux classes Java (Etudiant), SQL parle aux tables (etudiants)."),
                ("Pourquoi Object[] pour countParFiliere ?", "La requête retourne 2 colonnes différentes : texte + nombre."),
            ],
        },
        {
            "name": "AMETOWOSSI Dioos",
            "section": "§6.3 Service et @Transactional",
            "file": "EtudiantService.java",
            "master": [
                "@Transactional sur sauvegarder, inscrire, supprimer, mettreAJour.",
                "inscrire() : charge étudiant + cours, appelle ajouterCours(), save.",
                "supprimer() : nettoie d'abord les liens ManyToMany, puis delete.",
                "mettreAJour() : pas de save() — objet Managed, UPDATE auto au commit.",
            ],
            "script": [
                "« Le Service est le cerveau métier. Le contrôleur lui donne des ordres simples.",
                "inscrire(etudiantId, coursId) charge les deux entités et les lie.",
                "@Transactional crée un tunnel sécurisé : si une erreur survient, ROLLBACK — tout est annulé.",
                "Pour supprimer un étudiant, on retire d'abord l'étudiant de tous ses cours, sinon la base refuse (contrainte d'intégrité).",
                "Pour mettreAJour, Hibernate détecte seul les changements et génère l'UPDATE — c'est la magie de l'état Managed.",
                "LASSO va faire la démonstration web en direct. »",
            ],
            "demo": "Montrer inscrire() et supprimer() dans EtudiantService.java.",
            "qa": [
                ("C'est quoi ROLLBACK ?", "Annulation de toutes les modifications si une exception est levée."),
                ("Pourquoi pas de SQL dans le Service ?", "Le Service appelle le Repository ; Hibernate génère le SQL."),
            ],
        },
        {
            "name": "LASSO Bérénice Erica",
            "section": "§7 Démo web — Contrôleurs",
            "file": "EtudiantController.java, CoursController.java",
            "master": [
                "@Controller, @RequestMapping, @GetMapping, @PostMapping.",
                "@Valid + BindingResult : validation formulaire.",
                "Model : passe les données au HTML Thymeleaf.",
                "redirect: après POST pour éviter le rechargement F5.",
            ],
            "script": [
                "« Je vous montre l'application en direct dans le navigateur.",
                "Liste des étudiants : recherche par nom, filtre par filière.",
                "Je crée un nouvel étudiant — le formulaire valide email et âge.",
                "Je modifie un étudiant — Hibernate fait un UPDATE automatique.",
                "Même logique pour les cours sur /cours.",
                "Le contrôleur reçoit la requête HTTP, appelle le service, renvoie la vue HTML.",
                "[Membre 9 ou moi] montre la console H2 et les requêtes JPQL. »",
            ],
            "demo": "LIVE : créer étudiant, modifier, supprimer (ou inscription si pas fait par KABLEGNON).",
            "qa": [
                ("C'est quoi Thymeleaf ?", "Moteur qui génère du HTML à partir des objets Java (th:text=\"${etudiant.nom}\")."),
                ("Pourquoi redirect après POST ?", "Pour éviter le message « renvoyer le formulaire » au F5."),
            ],
        },
    ]

    for m in members:
        h2(doc, f"D.{m['name']}")
        h3(doc, "Section rapport")
        para(doc, m["section"])
        h3(doc, "Fichier à ouvrir")
        para(doc, m["file"])
        h3(doc, "À maîtriser")
        for item in m["master"]:
            bullet(doc, item)
        h3(doc, "Script oral (à répéter)")
        for line in m["script"]:
            quote(doc, line)
        h3(doc, "Démonstration")
        para(doc, m["demo"])
        h3(doc, "Questions possibles du professeur")
        for q, a in m["qa"]:
            para(doc, f"Q : {q}", bold=True)
            para(doc, f"R : {a}")

    page_break(doc)

    # ========== PARTIE E - MEMBRE 9 + PLANNING ==========
    h1(doc, "PARTIE E — 9e membre (à compléter) + Planning répétition")
    h2(doc, "E.1. Fiche 9e membre — Console H2 et requêtes JPQL")
    quote(doc, "« Je vais vous montrer ce que Hibernate a créé en coulisses dans la base H2. »")
    bullet(doc, "Ouvrir http://localhost:8080/h2-console")
    bullet(doc, "JDBC URL : jdbc:h2:mem:jpadb | User : sa | Password : vide")
    bullet(doc, "Montrer tables ETUDIANTS, COURS, INSCRIPTIONS et quelques lignes")
    bullet(doc, "Ouvrir /etudiants/requetes : étudiants majeurs, par cours, stats par filière")
    bullet(doc, "Montrer la console Java avec show-sql=true (requêtes SQL générées)")
    quote(doc, "« Voici la preuve que JPA traduit bien nos objets Java en SQL réel. »")

    h2(doc, "E.2. Planning de répétition (recommandé)")
    table(
        doc,
        ["Quand", "Action", "Qui"],
        [
            ["J-3", "Chacun lit sa fiche (Partie D) + teste sa démo", "Tous"],
            ["J-2", "Répétition complète chronométrée (max 30 min)", "Tous"],
            ["J-1", "ADJIGNON vérifie lancement sur PC de salle", "Chef"],
            ["Jour J", "Arrivée -10 min, lancer app, onglets prêts", "Chef + LASSO + 9e"],
            ["Après exposé", "Remise rapport + réponses questions", "Chef"],
        ],
    )

    h2(doc, "E.3. Phrases à éviter / à privilégier")
    table(
        doc,
        ["À éviter", "À dire plutôt"],
        [
            ["« On a copié sur internet »", "« Nous avons suivi la documentation Spring et les cours de POO »"],
            ["« Je ne sais pas, ce n'est pas ma partie »", "« [Prénom] peut préciser, mais globalement c'est… »"],
            ["Lire le rapport mot à mot", "Parler avec vos mots en regardant le code ou l'écran"],
            ["« Ça marche par magie »", "« Hibernate génère le SQL grâce aux annotations »"],
        ],
    )

    para(doc, "— Fin du guide — Bonne exposé au Groupe 6 !", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=20)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(f"Guide genere : {OUT}")


if __name__ == "__main__":
    build()
