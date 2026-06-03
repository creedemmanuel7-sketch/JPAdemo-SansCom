"""Genere les fiches individuelles d'exposition pour le Groupe 6."""
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = Path(__file__).parent / "Rapport" / "Fiches_Individuelles_Exposition.docx"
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
    font(r, size=13, bold=True, color=RGBColor(0x2E, 0x74, 0xB5))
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
            for r in cells[i].paragraphs[0].runs:
                font(r, size=10)
    doc.add_paragraph()

def page_break(doc):
    doc.add_page_break()

def build():
    doc = Document()
    for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(doc.sections[0], m, Cm(2.5))
    doc.styles["Normal"].font.name = FONT
    doc.styles["Normal"].font.size = Pt(12)

    # PAGE DE TITRE / PREMIERE SECTION
    para(doc, "FICHES INDIVIDUELLES DE PRÉPARATION APPROFONDIE", bold=True, size=18, align=WD_ALIGN_PARAGRAPH.CENTER, after=6)
    para(doc, "Exposition JPA Demo — Persistance Objet", size=13, align=WD_ALIGN_PARAGRAPH.CENTER, after=18)
    
    # ========== PARTIE COMMUNE ==========
    h1(doc, "Le Décalage Objet-Relationnel (Impedance Mismatch) :")
    
    para(doc, "En Java (POO) : ", bold=True, after=3)
    para(doc, "On gère des Objets connectés par des références (pointeurs en mémoire vive), avec des concepts d'héritage, d'encapsulation et de polymorphisme. Les données sont volatiles (disparaissent à l'arrêt de la RAM).")
    
    para(doc, "En SQL (Relationnel) : ", bold=True, after=3)
    para(doc, "On gère des Tables (lignes/colonnes) reliées par des clés primaires et étrangères (FOREIGN KEY).")
    
    para(doc, "Le pont : ", bold=True, after=3)
    para(doc, "JPA (Java Persistence API) est la norme Java qui définit comment lier les deux mondes. Hibernate est l'outil (le moteur physique) qui traduit automatiquement le code Java en requêtes SQL.")

    h1(doc, "Le Cycle de Vie d'une Entité JPA :")
    
    para(doc, "Transient (Nouveau) : ", bold=True, after=3)
    para(doc, "L'objet Java vient d'être créé avec new, la base de données ne le connaît pas encore.")
    
    para(doc, "Managed (Géré) : ", bold=True, after=3)
    para(doc, "L'objet est associé à une session Hibernate (grâce à @Transactional ou après un .save()). Toute modification de ses attributs Java sera automatiquement répercutée en base (via le mécanisme de Dirty Checking) lors du commit, sans avoir besoin de rappeler .save().")
    
    para(doc, "Detached (Détaché) : ", bold=True, after=3)
    para(doc, "La transaction est finie, l'objet existe en base mais Hibernate ne surveille plus ses changements Java.")
    
    para(doc, "Removed (Supprimé) : ", bold=True, after=3)
    para(doc, "L'objet est marqué pour suppression et sera effacé de la base à la fin de la transaction.")

    h1(doc, "Le flux de données (MVC + Service) :")
    para(doc, "Navigateur (HTTP) ⟶ Contrôleur (Web) ⟶ Service (Métier + Transaction) ⟶ Repository (Accès BD) ⟶ Hibernate ⟶ Base H2")

    page_break(doc)

    # ========== PARTIE II ==========
    h1(doc, "PARTIE II : Fiches individuelles de préparation approfondie")

    # ========== MEMBRE 1 ==========
    h2(doc, "👨💼 MEMBRE 1 : ADJIGNON Kokou Crédo Gérald (Chef de groupe)")
    para(doc, "Section : ", bold=True, after=3)
    para(doc, "Introduction générale, initialisation des données et Conclusion.")
    para(doc, "Fichier clé dans l'IDE : ", bold=True, after=3)
    para(doc, "JpaDemoApplication.java")

    h3(doc, "1. Ce qu'il doit savoir")
    para(doc, "Concept Global : ", bold=True, after=3)
    para(doc, "Le fonctionnement d'une application Spring Boot. @SpringBootApplication est une annotation \"parapluie\" qui combine @Configuration (permet de définir des beans), @EnableAutoConfiguration (configure automatiquement les dépendances du pom.xml, comme H2 et Tomcat) et @ComponentScan (recherche les classes annotées @Controller, @Service, @Repository dans les sous-packages).")
    para(doc, "Technique spécifique : ", bold=True, after=3)
    para(doc, "L'interface CommandLineRunner. C'est un point d'extension de Spring Boot. La méthode run(String... args) is exécutée immédiatement après le démarrage complet du serveur d'application.")
    para(doc, "Le code d'initialisation : ", bold=True, after=3)
    para(doc, "Ton rôle est d'expliquer comment la base H2 (qui démarre vide en mémoire vive) est peuplée automatiquement grâce à la méthode initData(). Tu appelles service.sauvegarder() et service.inscrire() pour créer 6 cours, 6 étudiants et 18 liaisons d'inscription.")

    h3(doc, "2. Ce qu'il doit faire")
    bullet(doc, "Lancer l'environnement de développement (IntelliJ ou Eclipse) sur le PC de présentation avant l'entrée du professeur.")
    bullet(doc, "Ouvrir le fichier JpaDemoApplication.java et mettre en surbrillance l'annotation @SpringBootApplication (ligne 10-18) et le bean CommandLineRunner (lignes 21-40).")
    bullet(doc, "Avoir 4 onglets prêts dans le navigateur : http://localhost:8080 (liste), /cours, /etudiants/requetes et /h2-console.")

    h3(doc, "3. Ce qu'il doit dire (Script de soutenance)")
    quote(doc, "« Bonjour Monsieur, bonjour à tous. Nous sommes le Groupe 6. Notre présentation porte sur la persistance des objets Java à travers l'API standard JPA, implémentée by Hibernate, au sein d'une application moderne Spring Boot.\n\nEn programmation orientée objet, la problématique majeure est la volatilité des données. Nos objets vivent en mémoire vive et s'effacent à la fermeture de l'application. Pour y remédier, nous utilisons des bases de données relationnelles. Cependant, mapper manuellement du code orienté objet vers des tables SQL via JDBC classique est extrêmement lourd, répétitif et sujet aux erreurs.\n\nJPA résout ce problème en agissant comme une couche d'abstraction automatique. Pour illustrer cela, nous avons développé une application universitaire de gestion des inscriptions.\n\nNotre point d'entrée, que vous voyez à l'écran, est la classe JpaDemoApplication. Grâce à l'annotation @SpringBootApplication, Spring Boot configure automatiquement un serveur web Tomcat intégré sur le port 8080 et scanne notre projet. Afin de vous présenter une démonstration vivante, nous avons implémenté un CommandLineRunner qui peuple automatiquement la base de données H2 en mémoire avec un jeu d'essai de 6 étudiants, 6 cours et 18 inscriptions dès que l'application démarre.\n\nJe cède maintenant la parole à AMEGNIGNON, qui va vous détailler les objectifs de notre étude. »")

    h3(doc, "4. Défense face aux questions du professeur")
    para(doc, "Q : Pourquoi utiliser H2 et pas MySQL ou PostgreSQL ?", bold=True, after=3)
    para(doc, "R : « H2 est une base de données SQL en mémoire ultra-rapide. Elle est parfaite pour une démonstration académique, car elle ne nécessite aucune installation sur le poste client. La base est créée au démarrage et détruite à l'arrêt (cycle \"create-drop\"), ce qui nous garantit de repartir d'un état propre à chaque exécution. En production, il suffirait de modifier 3 lignes dans le fichier application.properties pour basculer sur un serveur MySQL ou PostgreSQL sans changer une seule ligne de code Java. »")
    para(doc, "Q : Que se passe-t-il si deux CommandLineRunner sont déclarés dans l'application ?", bold=True, after=3)
    para(doc, "R : « Spring Boot les exécutera tous les deux au démarrage. On peut utiliser l'annotation @Order pour définir précisément leur ordre d'exécution. »")

    page_break(doc)

    # ========== MEMBRE 2 ==========
    h2(doc, "🧑💻 MEMBRE 2 : AMEGNIGNON Dylan Ariel Folly Christ")
    para(doc, "Section : ", bold=True, after=3)
    para(doc, "Objectifs pédagogiques et fonctionnels du projet.")
    para(doc, "Fichier clé dans l'IDE : ", bold=True, after=3)
    para(doc, "Rapport_Professeur_POO.docx (Section 2) / Fichier de spécification fonctionnelle.")

    h3(doc, "1. Ce qu'il doit savoir")
    para(doc, "Concept Global : ", bold=True, after=3)
    para(doc, "Les exigences d'une application de niveau entreprise. Il doit comprendre pourquoi la validation des données doit se faire à plusieurs niveaux (validation de contrainte métier avant la base de données).")
    para(doc, "Technique spécifique : ", bold=True, after=3)
    para(doc, "Il doit expliquer les 6 objectifs majeurs :\n- Compréhension de l'ORM (automatisation SQL).\n- Modélisation des Entités (mapping des propriétés).\n- Gestion de l'association Many-to-Many (le point le plus complexe en base relationnelle).\n- Exploitation de Spring Data JPA (abstraction des requêtes).\n- Intégrité transactionnelle (le concept ACID).\n- Conception d'une interface utilisateur MVC fluide et sécurisée.")

    h3(doc, "2. Ce qu'il doit faire")
    bullet(doc, "Afficher à l'écran le schéma fonctionnel du projet ou la section 2 du rapport.")
    bullet(doc, "Pointer avec la souris ou un pointeur laser les six objectifs listés sur la diapositive correspondante.")

    h3(doc, "3. Ce qu'il doit dire (Script de soutenance)")
    quote(doc, "« Merci ADJIGNON. Pour structurer notre démarche d'ingénierie, notre groupe s'est fixé six objectifs pédagogiques et techniques précis.\n\nPremièrement, nous voulions comprendre le fonctionnement interne d'un ORM, c'est-à-dire comment Hibernate intercepte nos objets Java pour générer des requêtes SQL optimisées. Deuxièmement, nous devions maîtriser le mapping des entités simples en utilisant des contraintes de validation strictes au niveau du code Java (comme @NotBlank ou @Email) pour éviter que des données corrompues ne polluent notre base. Troisièmement, l'objectif central était de modéliser une relation bidirectionnelle complexe de type \"plusieurs-à-plusieurs\" (Many-to-Many) entre des étudiants et des cours, ce qui implique la gestion rigoureuse d'une table d'association nommée inscriptions. Quatrièmement, nous souhaitions utiliser la puissance de Spring Data JPA pour éliminer le code répétitif (le Boilerplate code) en écrivant de simples interfaces plutôt que des implémentations de requêtes SQL. Cinquièmement, il était crucial de sécuriser nos opérations d'écriture en utilisant le principe des transactions pour garantir le respect des propriétés ACID. Enfin, notre sixième objectif était de fournir une interface utilisateur web dynamique et ergonomique développée avec Thymeleaf pour démontrer en temps réel l'ensemble de ces fonctionnalités.\n\nJe laisse la parole à KETI pour aborder les concepts théoriques de notre architecture de données. »")

    h3(doc, "4. Défense face aux questions du professeur")
    para(doc, "Q : Quel est le plus grand risque lors de l'implémentation d'une relation Many-to-Many ?", bold=True, after=3)
    para(doc, "R : « Le risque majeur est la désynchronisation des objets en mémoire. Si on ajoute un cours à un étudiant en Java sans ajouter cet étudiant à la liste interne du cours, la relation devient asymétrique. En base de données, cela peut provoquer des erreurs d'insertion ou des données incohérentes. Nous avons résolu cela en encapsulant cette logique dans des méthodes de synchronisation helper. »")

    page_break(doc)

    # ========== MEMBRE 3 ==========
    h2(doc, "🎓 MEMBRE 3 : KETI Kokou Elom Augustin")
    para(doc, "Section : ", bold=True, after=3)
    para(doc, "Rappels théoriques de l'ORM et mapping d'entités simples.")
    para(doc, "Fichier clé dans l'IDE : ", bold=True, after=3)
    para(doc, "Etudiant.java (lignes 1 à 49)")

    h3(doc, "1. Ce qu'il doit savoir")
    para(doc, "Concept Global : ", bold=True, after=3)
    para(doc, "Les annotations JPA fondamentales issues du package jakarta.persistence.")
    para(doc, "Technique spécifique : ", bold=True, after=3)
    para(doc, "@Entity : Indique que la classe Java est une entité persistante. Hibernate va lui associer une table SQL.\n@Table(name = \"etudiants\") : Permet de forcer le nom de la table SQL en minuscules et au pluriel (bonne pratique SQL), plutôt que de laisser Hibernate utiliser le nom de la classe par défaut.\n@Id et @GeneratedValue(strategy = GenerationType.IDENTITY) : Marque la clé primaire. IDENTITY indique que l'auto-incrémentation est déléguée au moteur de la base de données (ex: AUTO_INCREMENT en H2/MySQL).\n@Column(nullable = false, length = 100) : Définit les contraintes physiques de la table SQL (la colonne ne peut pas être nulle, taille max de 100 caractères).\nValidation vs Contrainte SQL : @NotBlank (Jakarta Validation) bloque l'erreur côté Java avant d'envoyer la requête SQL à la base. @Column(nullable = false) is une contrainte de secours écrite directement dans le schéma de la table SQL.")

    h3(doc, "2. Ce qu'il doit faire")
    bullet(doc, "Ouvrir Etudiant.java dans l'IDE.")
    bullet(doc, "Zoomer sur les déclarations de variables (lignes 20-48). Montrer le double niveau de sécurité : l'annotation de validation (ex: @Email) juste au-dessus de l'annotation physique SQL (@Column).")

    h3(doc, "3. Ce qu'il doit dire (Script de soutenance)")
    quote(doc, "« Merci AMEGNIGNON. Pour matérialiser ces objectifs, nous avons écrit nos modèles sous forme d'Entités JPA. Regardons la classe Etudiant.java.\n\nÀ la ligne 10, l'annotation @Entity indique à Hibernate que cette classe doit être mappée en base de données. Pour des raisons de propreté et de convention SQL, nous utilisons @Table(name = \"etudiants\") pour forcer le nom de la table au pluriel et en minuscules.\n\nLa clé primaire est modélisée à la ligne 20 avec @Id. Nous avons choisi la stratégie @GeneratedValue(strategy = GenerationType.IDENTITY). Cela signifie que c'est la base de données qui gère elle-même l'attribution séquentielle des identifiants (1, 2, 3...), ce qui évite les conflits d'accès concurrentiels.\n\nUne particularité importante de notre implémentation est la double validation. Prenez le champ email à la ligne 34. D'une part, nous avons des validations de niveau applicatif Java avec @NotBlank, @Email et une expression régulière stricte (@Pattern) qui garantit le format de l'e-mail. D'autre part, nous avons défini @Column(unique = true, nullable = false). Si une donnée invalide passe à travers la sécurité applicative, la base de données lèvera immédiatement une exception physique d'intégrité pour rejeter la transaction.\n\nC'est cette rigueur de mapping qui garantit la robustesse de l'application. Je passe la parole à HEINDE pour vous présenter l'architecture système et la configuration globale. »")

    h3(doc, "4. Défense face aux questions du professeur")
    para(doc, "Q : Quelle est la différence entre @NotNull, @NotEmpty et @NotBlank ?", bold=True, after=3)
    para(doc, "R : « @NotNull vérifie simplement que l'objet n'est pas nul, mais accepte une chaîne vide \"\". @NotEmpty vérifie que la chaîne n'est pas nulle et que sa taille est supérieure à 0, mais accepte des espaces \"   \". @NotBlank est la plus stricte : elle garantit que la chaîne contient au moins un caractère non blanc. »")
    para(doc, "Q : Pourquoi avoir créé un constructeur vide sans argument dans l'entité ?", bold=True, after=3)
    para(doc, "R : « C'est une obligation absolue de la spécification JPA. Hibernate utilise la réflexion Java pour instancier dynamiquement l'objet en appelant d'abord ce constructeur par défaut (vide), puis il utilise les setters ou l'accès direct aux champs pour injecter les données lues depuis la base. »")

    page_break(doc)

    # ========== MEMBRE 4 ==========
    h2(doc, "🏗️ MEMBRE 4 : HEINDE Jean-Pierre Elom")
    para(doc, "Section : ", bold=True, after=3)
    para(doc, "Architecture technique, dépendances Maven et configuration système.")
    para(doc, "Fichiers clés dans l'IDE : ", bold=True, after=3)
    para(doc, "pom.xml et application.properties")

    h3(doc, "1. Ce qu'il doit savoir")
    para(doc, "Concept Global : ", bold=True, after=3)
    para(doc, "L'architecture MVC (Modèle-Vue-Contrôleur) étendue. Il doit être capable d'expliquer pourquoi nous avons découpé le code en couches distinctes pour respecter le principe de responsabilité unique (Solid).")
    para(doc, "Technique spécifique : ", bold=True, after=3)
    para(doc, "pom.xml : Les starters Spring Boot (spring-boot-starter-web pour le serveur web, spring-boot-starter-data-jpa pour l'infrastructure JPA/Hibernate, spring-boot-starter-thymeleaf pour le rendu HTML côté serveur).\napplication.properties :\n- spring.datasource.url=jdbc:h2:mem:jpadb : Indique que la base H2 est stockée en RAM (mem).\n- spring.jpa.hibernate.ddl-auto=create-drop : Hibernate génère automatiquement les tables SQL à partir du code Java lors du démarrage, et les détruit proprement à l'arrêt de l'application.\n- spring.jpa.show-sql=true : Affiche dans la console Java toutes les requêtes SQL réelles exécutées par Hibernate (très important pour le débogage et l'exposé).")

    h3(doc, "2. Ce qu'il doit faire")
    bullet(doc, "Ouvrir le fichier pom.xml et montrer les dépendances Spring Boot (lignes 25-52).")
    bullet(doc, "Ouvrir application.properties et mettre en surbrillance la ligne spring.jpa.show-sql=true.")

    h3(doc, "3. Ce qu'il doit dire (Script de soutenance)")
    quote(doc, "« Merci KETI. Pour faire tourner nos entités, nous avons mis en place une architecture modulaire en couches, conforme aux standards de l'industrie.\n\nNotre fichier de configuration de build pom.xml, que vous voyez à l'écran, orchestre nos dépendances. Grâce aux Starters de Spring Boot, nous importons de manière cohérente le moteur web Tomcat, le moteur de persistance Spring Data JPA basé sur Hibernate, et le moteur de templates Thymeleaf.\n\nLa configuration physique de notre environnement se trouve dans application.properties. C'est ici que nous définissons le comportement d'Hibernate. Nous avons configuré la propriété spring.jpa.hibernate.ddl-auto sur la valeur create-drop. Au démarrage, Hibernate analyse les annotations @Entity de Etudiant.java et Cours.java pour générer automatiquement en base H2 les tables SQL physiques. À la fermeture de l'application, ces tables sont détruites.\n\nDe plus, en activant spring.jpa.show-sql=true, nous forçons Hibernate à afficher dans la console toutes les requêtes SQL réelles qu'il génère. Cela nous permet de prouver que notre code Java orienté objet est parfaitement traduit en requêtes relationnelles optimisées.\n\nJe passe maintenant la parole à KABLEGNON pour la pièce maîtresse technique de notre application : la gestion de l'association Many-to-Many. »")

    h3(doc, "4. Défense face aux questions du professeur")
    para(doc, "Q : En production, conserveriez-vous ddl-auto=create-drop ?", bold=True, after=3)
    para(doc, "R : « Absolument pas. En production, cela détruirait toutes nos données clients à chaque redémarrage du serveur. Pour la production, nous utiliserions la valeur validate (Hibernate vérifie simplement que les tables correspondent au code Java sans les modifier) ou none. Nous utiliserions des outils de migration de base de données professionnels comme Flyway ou Liquibase pour gérer l'évolution de notre schéma SQL de manière sécurisée. »")

    page_break(doc)

    # ========== MEMBRE 5 ==========
    h2(doc, "🔗 MEMBRE 5 : KABLEGNON Abwe Grace Kokou")
    para(doc, "Section : ", bold=True, after=3)
    para(doc, "Modélisation de la relation bidirectionnelle Many-to-Many.")
    para(doc, "Fichiers clés dans l'IDE : ", bold=True, after=3)
    para(doc, "Etudiant.java (lignes 50-80) et Cours.java (lignes 30-32)")

    h3(doc, "1. Ce qu'il doit savoir")
    para(doc, "Concept Global : ", bold=True, after=3)
    para(doc, "L'association N-N (Many-to-Many). Dans une base de données relationnelle, il est impossible de lier directement deux tables dans une relation plusieurs-à-plusieurs. Il faut obligatoirement créer une table de jointure physique intermédiaire (contenant deux clés étrangères pointant vers les tables principales).")
    para(doc, "Technique spécifique : ", bold=True, after=3)
    para(doc, "Le côté propriétaire (Owner side) : C'est l'entité qui possède l'annotation @JoinTable. Dans notre cas, c'est Etudiant. La table de jointure physique est nommée inscriptions avec les colonnes etudiant_id et cours_id.\nLe côté inverse (Inverse side) : C'est Cours.java avec @ManyToMany(mappedBy = \"cours\"). Le paramètre mappedBy indique à Hibernate que la relation est déjà définie et configurée dans le champ cours de la classe Etudiant. Sans ce mappedBy, Hibernate ferait l'erreur majeure de générer deux tables de jointure différentes !\nSynchronisation bidirectionnelle : Les méthodes ajouterCours(Cours c) et retirerCours(Cours c) modifient simultanément les deux listes en mémoire Java (this.cours.add(c) et c.getEtudiants().add(this)).\nFetchType.LAZY : Charge les relations uniquement à la demande pour économiser de la mémoire RAM (évite de charger tous les cours d'un étudiant lorsqu'on veut juste afficher son nom).")

    h3(doc, "2. Ce qu'il doit faire")
    bullet(doc, "Ouvrir Etudiant.java à la ligne 50 et pointer l'annotation @JoinTable.")
    bullet(doc, "Ouvrir Cours.java à la ligne 30 pour montrer le mappedBy = \"cours\".")
    bullet(doc, "Montrer les méthodes d'aide de synchronisation (ajouterCours et retirerCours) dans Etudiant.java (lignes 71-80).")

    h3(doc, "3. Ce qu'il doit dire (Script de soutenance)")
    quote(doc, "« Merci HEINDE. Nous abordons maintenant le cœur algorithmique et technique de notre persistance : la relation bidirectionnelle plusieurs-à-plusieurs.\n\nD'un point de vue métier, un étudiant peut s'inscrire à plusieurs cours, et un cours peut accueillir plusieurs étudiants. En SQL relationnel classique, cette relation ne peut pas être directe : elle exige une table de jointure intermédiaire.\n\nGrâce à JPA, nous avons modélisé cette complexité de manière très élégante. Dans la classe Etudiant, que vous voyez à l'écran à la ligne 50, nous avons déclaré l'annotation @ManyToMany. C'est Etudiant qui est défini comme le \"propriétaire\" de la relation. Nous configurons la table physique de jointure à l'aide de @JoinTable, en la nommant inscriptions. Elle contient deux colonnes physiques : etudiant_id et cours_id.\n\nPour que la relation soit bidirectionnelle, nous sommes allés dans Cours.java. À la ligne 30, nous avons ajouté @ManyToMany(mappedBy = \"cours\"). La mention mappedBy est cruciale : elle informe Hibernate que la clé physique est gérée par la classe Etudiant, évitant ainsi la création erronée d'une deuxième table de jointure.\n\nEnfin, pour garantir l'intégrité de nos objets en mémoire vive, nous avons implémenté les méthodes de synchronisation ajouterCours et retirerCours à la ligne 71 de Etudiant.java. Ces méthodes mettent à jour simultanément la liste des cours de l'étudiant et la liste des étudiants du cours.\n\nJe laisse la parole à ISSA qui va vous montrer comment interroger ces structures de données à travers la couche Repository. »")

    h3(doc, "4. Défense face aux questions du professeur")
    para(doc, "Q : Pourquoi avoir configuré FetchType.LAZY plutôt que EAGER ?", bold=True, after=3)
    para(doc, "R : « Le chargement paresseux (LAZY) est une excellente pratique de performance. Si nous avions choisi EAGER (chargement immédiat), à chaque fois que nous chargerions un étudiant, Hibernate effectuerait automatiquement des requêtes SQL de jointure lourdes pour charger tous les cours associés en mémoire, même si nous voulions juste afficher son nom dans une liste simple. Avec LAZY, Hibernate ne va chercher les cours en base que si notre code Java appelle explicitement .getCours(). »")
    para(doc, "Q : Qu'est-ce que le problème de requêtes en N+1 avec LAZY, et comment l'éviter ?", bold=True, after=3)
    para(doc, "R : « C'est un problème où, pour charger N étudiants et leurs cours, Hibernate fait 1 requête pour récupérer les étudiants, puis N requêtes supplémentaires pour charger les cours de chaque étudiant individuellement. Pour l'éviter dans des traitements massifs, on utilise une requête JPQL avec un JOIN FETCH (par exemple : SELECT e FROM Etudiant e JOIN FETCH e.cours) qui récupère tout en une seule requête SQL optimisée. »")

    page_break(doc)

    # ========== MEMBRE 6 ==========
    h2(doc, "💾 MEMBRE 6 : ISSA J. Rayan")
    para(doc, "Section : ", bold=True, after=3)
    para(doc, "La couche d'accès aux données (Repository) et les requêtes JPQL.")
    para(doc, "Fichier clé dans l'IDE : ", bold=True, after=3)
    para(doc, "EtudiantRepository.java")

    h3(doc, "1. Ce qu'il doit savoir")
    para(doc, "Concept Global : ", bold=True, after=3)
    para(doc, "L'abstraction Repository. Spring Data JPA utilise le design pattern Repository pour éliminer l'écriture manuelle des classes d'implémentation d'accès aux données (DAO).")
    para(doc, "Technique spécifique : ", bold=True, after=3)
    para(doc, "extends JpaRepository<Etudiant, Long> : L'interface hérite de plus de 30 méthodes CRUD prêtes à l'emploi (save(), findAll(), findById(), deleteById()).\nQuery Methods (Requêtes dérivées) : Spring Data JPA analyse le nom de la méthode Java pour générer automatiquement le SQL sous-jacent. Exemple : findByNomContainingIgnoreCase(String nom) est traduit en SELECT * FROM etudiants WHERE LOWER(nom) LIKE LOWER('%...%').\nJPQL (Java Persistence Query Language) : Langage de requête orienté objet. On n'écrit pas la requête sur les tables physiques de la base de données, mais sur les classes d'entités Java.\n@Query(\"SELECT e FROM Etudiant e JOIN e.cours c WHERE c.id = :coursId\") : Cette requête utilise un JOIN sur la relation d'objet e.cours pour traverser la table d'association invisible inscriptions et récupérer tous les étudiants inscrits à un cours spécifique.")

    h3(doc, "2. Ce qu'il doit faire")
    bullet(doc, "Ouvrir EtudiantRepository.java.")
    bullet(doc, "Sélectionner avec la souris la méthode findEtudiantsByCours (lignes 26-27). Montrer que la requête JPQL manipule l'objet Etudiant e et sa propriété e.cours, et non les tables physiques SQL.")

    h3(doc, "3. Ce qu'il doit dire (Script de soutenance)")
    quote(doc, "« Merci KABLEGNON. Pour interagir avec notre modèle de données, nous avons implémenté la couche Repository. Dans notre projet, cette couche est représentée par l'interface EtudiantRepository.\n\nRemarquez à la ligne 14 que notre interface hérite de JpaRepository. C'est ici que réside la puissance de Spring Data JPA : nous n'avons écrit aucune ligne d'implémentation SQL ou JDBC pour les opérations classiques. Spring génère automatiquement en tâche de fond le code nécessaire pour insérer, modifier ou supprimer nos étudiants.\n\nPour les requêtes personnalisées simples, nous utilisons la génération par signature de méthode. Par exemple, à la ligne 20, la signature findByNomContainingIgnoreCase suffit à Spring pour générer un filtre SQL LIKE insensible à la casse.\n\nPour les besoins plus complexes, nous exploitons le langage JPQL à l'aide de l'annotation @Query. Regardez la ligne 26 : nous récupérons les étudiants inscrits à un cours particulier. La force du JPQL est qu'il s'exprime de manière totalement orientée objet. Nous écrivons FROM Etudiant e JOIN e.cours c. Nous ne mentionnons jamais la table physique SQL inscriptions. Hibernate analyse notre mapping et génère automatiquement la requête SQL physique avec la jointure SQL adéquate.\n\nJe passe maintenant la parole à AMETOWOSSI pour la couche Service et la gestion des transactions. »")

    h3(doc, "4. Défense face aux questions du professeur")
    para(doc, "Q : Quelle est la différence fondamentale entre SQL et JPQL ?", bold=True, after=3)
    para(doc, "R : « Le SQL manipule des tables et des colonnes physiques de la base de données (sensible à la casse des tables SQL). Le JPQL manipule des classes d'entités Java et leurs propriétés (attributs déclarés dans notre code Java). Le JPQL est indépendant du moteur de base de données utilisé ; Hibernate se charge de le traduire dans le dialecte SQL spécifique de la base connectée (H2, MySQL, Oracle, etc.). »")
    para(doc, "Q : Pourquoi la méthode countParFiliere() renvoie-t-elle une List<Object[]> ?", bold=True, after=3)
    para(doc, "R : « Parce que la requête effectue un regroupement (GROUP BY filiere) et sélectionne deux colonnes de types différents : le nom de la filière (une chaîne de caractères String) et le nombre d'étudiants (un entier Long). Chaque élément Object[] de la liste représente une ligne de résultat contenant ces deux valeurs. »")

    page_break(doc)

    # ========== MEMBRE 7 ==========
    h2(doc, "🧠 MEMBRE 7 : AMETOWOSSI Dioos")
    para(doc, "Section : ", bold=True, after=3)
    para(doc, "La couche Service et la gestion transactionnelle.")
    para(doc, "Fichier clé dans l'IDE : ", bold=True, after=3)
    para(doc, "EtudiantService.java (lignes 41-91)")

    h3(doc, "1. Ce qu'il doit savoir")
    para(doc, "Concept Global : ", bold=True, after=3)
    para(doc, "L'architecture de service et la gestion des transactions. C'est dans cette couche que réside la \"logique métier\". C'est le garant des règles de gestion de l'application.")
    para(doc, "Technique spécifique : ", bold=True, after=3)
    para(doc, "@Transactional : Indique à Spring d'ouvrir une transaction de base de données au début de la méthode et de la fermer (commit) à la fin de la méthode. Si une exception non vérifiée (Runtime) survient durant l'exécution, la transaction est automatiquement annulée (Rollback), garantissant que la base de données reste dans un état cohérent.\nLe cas de la mise à jour (mettreAJour) : Dans cette méthode (lignes 42-53), on appelle trouverParId(id) pour charger l'étudiant depuis la base. Puis on applique les nouveaux setters. Fait remarquable : il n'y a aucun appel à etudiantRepo.save(). L'entité étant chargée au sein d'une méthode @Transactional, elle est dans l'état Managed. Hibernate garde une copie de l'état initial de l'objet et, à la fin de la transaction, compare l'état final de l'objet (Dirty Checking). S'il détecte un changement, il génère de lui-même la requête SQL UPDATE.\nLe cas de la suppression (supprimer) : Avant de supprimer un étudiant (lignes 56-65), il faut obligatoirement détruire ses liens d'inscriptions aux cours, sinon la base de données lèvera une erreur de contrainte de clé étrangère.")

    h3(doc, "2. Ce qu'il doit faire")
    bullet(doc, "Ouvrir EtudiantService.java dans l'IDE.")
    bullet(doc, "Mettre en surbrillance la méthode mettreAJour (lignes 42-53) et insister sur l'absence volontaire de la méthode .save() à la fin, pour briller techniquement devant le professeur.")

    h3(doc, "3. Ce qu'il doit dire (Script de soutenance)")
    quote(doc, "« Merci ISSA. Si la couche Repository gère les données brutes, la couche Service, quant à elle, représente le cerveau métier de notre application. Elle orchestre nos cas d'utilisation et garantit l'intégrité de notre base de données grâce aux transactions.\n\nToutes nos méthodes d'écriture sont sécurisées par l'annotation @Transactional de Jakarta. Cela signifie que la méthode s'exécute dans une bulle étanche : si une seule étape échoue (comme un crash réseau ou une contrainte violée), toutes les opérations SQL effectuées dans la méthode sont annulées par un mécanisme de Rollback automatique.\n\nLaissez-moi attirer votre attention sur notre méthode de mise à jour mettreAJour à la ligne 42. Vous remarquerez que nous ne faisons aucun appel à la méthode .save() du repository à la fin. C'est l'illustration parfaite du fonctionnement interne de JPA. L'étudiant étant récupéré depuis la base de données au sein d'un contexte transactionnel actif, il passe à l'état Managed. Hibernate surveille alors toutes ses propriétés Java. Lorsque la méthode se termine, la transaction est validée (commit) et Hibernate compare l'état de l'objet. S'il constate une modification, il génère automatiquement la requête SQL UPDATE nécessaire.\n\nDe plus, dans notre méthode de suppression supprimer à la ligne 56, nous prenons soin de nettoyer d'abord la relation Many-to-Many en désinscrivant l'étudiant de tous ses cours en mémoire Java avant de lancer la suppression physique de l'entité. Cela évite tout blocage lié aux contraintes d'intégrité de clés étrangères SQL.\n\nJe passe la parole à LASSO pour vous présenter l'interface utilisateur et la démonstration web. »")

    h3(doc, "4. Défense face aux questions du professeur")
    para(doc, "Q : Pourquoi séparer le Repository et le Service ? Pourquoi ne pas appeler le Repository directement depuis le Contrôleur ?", bold=True, after=3)
    para(doc, "R : « C'est une règle d'architecture essentielle. Le Repository ne doit avoir pour seule responsabilité que l'accès aux données. Le contrôleur, lui, ne doit s'occuper que de la réception des requêtes web et du formatage de la réponse. Si on mélangeait les deux, notre code deviendrait illisible et impossible à tester unitairement. La couche Service contient nos règles métier complexes (comme vérifier qu'un étudiant a l'âge requis avant de l'inscrire). C'est également à ce niveau que se gère la frontière transactionnelle. »")

    page_break(doc)

    # ========== MEMBRE 8 ==========
    h2(doc, "🌐 MEMBRE 8 : LASSO Bérénice Erica")
    para(doc, "Section : ", bold=True, after=3)
    para(doc, "La couche de présentation (Web Controller et Thymeleaf) et démonstration live.")
    para(doc, "Fichiers clés dans l'IDE : ", bold=True, after=3)
    para(doc, "EtudiantController.java (lignes 69-100) et templates/etudiants/liste.html")

    h3(doc, "1. Ce qu'il doit savoir")
    para(doc, "Concept Global : ", bold=True, after=3)
    para(doc, "L'interaction Web MVC. Elle doit être capable d'expliquer comment les requêtes HTTP (GET/POST) transitent vers le contrôleur et comment les données sont transmises à la vue HTML Thymeleaf à l'aide de l'objet Model.")
    para(doc, "Technique spécifique : ", bold=True, after=3)
    para(doc, "@Controller et @RequestMapping(\"/etudiants\") : Déclare la classe comme un contrôleur Spring MVC qui intercepte les requêtes web démarrant par le préfixe /etudiants.\n@Valid et BindingResult : À la ligne 79 de EtudiantController.java, l'annotation @Valid demande à Spring de lancer la validation des champs de l'étudiant (ceux configurés par KETI avec @NotBlank, etc.) avant d'entrer dans la méthode. Le BindingResult contient le résultat de cette validation (les erreurs s'il y en a).\nLe patron Post-Redirect-Get (PRG) : À la ligne 99, après une création réussie (requête POST), on retourne \"redirect:/etudiants\". Cela demande au navigateur de faire une nouvelle requête GET vers la liste. Cela empêche le problème classique où l'utilisateur rafraîchit la page avec F5 et soumet à nouveau le formulaire de création par erreur (doublon).")

    h3(doc, "2. Ce qu'il doit faire")
    bullet(doc, "Ouvrir l'application dans le navigateur (http://localhost:8080).")
    bullet(doc, "Effectuer une démonstration fluide :\n- Afficher la liste des étudiants.\n- Cliquer sur \"Nouveau\", saisir un formulaire valide pour créer un étudiant et valider.\n- Recommencer, mais saisir un e-mail invalide ou un âge interdit (ex: 12 ans) pour montrer le déclenchement des messages d'erreurs en rouge.\n- Aller sur le profil d'un étudiant et l'inscrire à un cours disponible.")

    h3(doc, "3. Ce qu'il doit dire (Script de soutenance)")
    quote(doc, "« Merci AMETOWOSSI. Pour donner vie à toute cette architecture de données, nous avons conçu une interface web dynamique et interactive. La couche de présentation est gérée par notre classe EtudiantController.\n\nLe contrôleur écoute les requêtes HTTP de l'utilisateur. Regardons par exemple le cas de la création d'un étudiant à la ligne 77. Lorsqu'un utilisateur clique sur \"Enregistrer\", une requête HTTP POST est envoyée. Notre contrôleur intercepte cette requête. Grâce à l'annotation @Valid, Spring Boot effectue instantanément les validations d'âge, de nom et d'e-mail que KETI a configurées dans notre entité.\n\nS'il y a la moindre erreur de saisie, le paramètre BindingResult l'enregistre et nous renvoyons immédiatement l'utilisateur vers le formulaire avec les messages d'erreur affichés de manière dynamique en rouge grâce aux balises Thymeleaf.\n\nSi le formulaire est parfaitement valide, nous sauvegardons l'étudiant via le service. Pour terminer l'action proprement, nous retournons un pattern redirect:/etudiants. Ce choix d'architecture, appelé Post-Redirect-Get, force le navigateur à rediriger l'utilisateur vers la liste via une requête GET propre. Cela élimine définitivement le risque de créer accidentellement un étudiant en double si l'utilisateur presse la touche F5 de son clavier.\n\nFaisons maintenant une démonstration en direct sur notre navigateur... [ACTION : Présenter la création d'un étudiant avec succès, puis forcer une erreur de saisie d'âge pour montrer la validation en direct.]\n\nJe cède la parole à notre neuvième intervenant qui va vous apporter la preuve ultime en ouvrant la console H2 en direct. »")

    h3(doc, "4. Défense face aux questions du professeur")
    para(doc, "Q : Qu'est-ce que l'objet Model utilisé en paramètre de vos méthodes GET ?", bold=True, after=3)
    para(doc, "R : « L'objet Model est un dictionnaire fourni par Spring MVC. Il sert de conteneur de transport pour les données. Nous y ajoutons nos objets (comme la liste des étudiants avec model.addAttribute()). Spring transmet ensuite ce modèle à notre moteur Thymeleaf, qui va pouvoir lire ces données pour générer dynamiquement les balises HTML correspondantes avant de renvoyer la page finale au navigateur. »")

    page_break(doc)

    # ========== MEMBRE 9 ==========
    h2(doc, "📊 MEMBRE 9 DISSANI François")
    para(doc, "Section : ", bold=True, after=3)
    para(doc, "Validation SQL directe via la console H2 et requêtes statistiques.")
    para(doc, "Fichier clé dans l'IDE : ", bold=True, after=3)
    para(doc, "application.properties (pour les paramètres JDBC) et Navigateur (/h2-console et /etudiants/requetes)")

    h3(doc, "1. Ce qu'il doit savoir")
    para(doc, "Concept Global : ", bold=True, after=3)
    para(doc, "Le stockage réel en base de données. Il doit être capable de prouver que l'abstraction Java s'est bien concrétisée sous forme de tables SQL relationnelles standard.")
    para(doc, "Technique spécifique : ", bold=True, after=3)
    para(doc, "H2 Console : Interface d'administration web intégrée à la dépendance H2 database.\nStructure SQL réelle : Il doit connaître les tables générées par Hibernate en base :\n- ETUDIANTS : colonnes ID, AGE, EMAIL, FILIERE, NOM, PRENOM.\n- COURS : colonnes ID, CREDITS, INTITULE.\n- INSCRIPTIONS : colonnes ETUDIANT_ID, COURS_ID (la table d'association Many-to-Many).\nRequêtes Statistiques : Montrer comment les requêtes complexes du repository (comme le calcul statistique du nombre d'étudiants par filière) se matérialisent sous forme de graphiques ou tableaux dans l'application.")

    h3(doc, "2. Ce qu'il doit faire")
    bullet(doc, "Dans le navigateur, ouvrir http://localhost:8080/h2-console.")
    bullet(doc, "Configurer l'URL JDBC sur jdbc:h2:mem:jpadb. Cliquer sur Connect.")
    bullet(doc, "Dérouler l'arbre des tables à gauche pour montrer la présence physique des trois tables ETUDIANTS, COURS et INSCRIPTIONS.")
    bullet(doc, "Lancer une requête SQL simple dans la console H2 : SELECT * FROM INSCRIPTIONS; pour montrer les associations d'identifiants créées lors de la démo de LASSO.")
    bullet(doc, "Ouvrir la page des requêtes de l'application (http://localhost:8080/etudiants/requetes) et montrer les statistiques calculées par le JPQL.")

    h3(doc, "3. Ce qu'il doit dire (Script de soutenance)")
    quote(doc, "« Merci LASSO. Pour terminer notre présentation, je vous propose d'explorer les coulisses de notre application en nous connectant directement à notre base de données SQL en mémoire H2.\n\nNous nous connectons via l'URL jdbc:h2:mem:jpadb. Comme vous pouvez le constater dans l'arbre de navigation à gauche, Hibernate a fidèlement traduit nos classes Java. Nous retrouvons bien la table COURS, la table ETUDIANTS et, de manière entièrement automatique, la table de jointure INSCRIPTIONS issue de notre relation Many-to-Many.\n\nExécutons en direct la requête SQL SELECT * FROM INSCRIPTIONS. Vous voyez à l'écran les liaisons physiques entre les identifiants d'étudiants et de cours. C'est la preuve irréfutable que JPA fait le pont parfait entre le monde objet et le monde relationnel.\n\nEnfin, si nous nous rendons sur notre page applicative /etudiants/requetes, nous constatons l'exécution de nos requêtes JPQL avancées. Hibernate traduit notre requête orientée objet de calcul statistique en une requête SQL optimisée comportant un GROUP BY et un ORDER BY DESC.\n\nJe redonne la parole à ADJIGNON pour notre conclusion générale. »")

    h3(doc, "4. Défense face aux questions du professeur")
    para(doc, "Q : Pourquoi la console H2 n'est-elle pas accessible en production ?", bold=True, after=3)
    para(doc, "R : « C'est une faille de sécurité majeure. La console H2 permet à n'importe qui de se connecter en direct et d'exécuter des requêtes destructrices comme DROP TABLE. En production, cette console est désactivée via la propriété spring.h2.console.enabled=false. »")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(f"Document genere avec succes : {OUT}")

if __name__ == "__main__":
    build()
