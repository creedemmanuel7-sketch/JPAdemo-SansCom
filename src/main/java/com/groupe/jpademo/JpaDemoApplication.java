package com.groupe.jpademo;

import com.groupe.jpademo.entity.Cours;
import com.groupe.jpademo.entity.Etudiant;
import com.groupe.jpademo.service.EtudiantService;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

@SpringBootApplication
public class JpaDemoApplication {

    public static void main(String[] args) {

        SpringApplication.run(JpaDemoApplication.class, args);

        System.out.println("\n======================================================");
        System.out.println("  🚀 Application JPA Demo démarrée avec succès !");
        System.out.println("  → Interface Web : http://localhost:8080");
        System.out.println("  → Console H2    : http://localhost:8080/h2-console");
        System.out.println("    (Note: L'URL JDBC est : jdbc:h2:file:./data/jpadb)");
        System.out.println("======================================================\n");
    }

    @Bean
    public CommandLineRunner initData(EtudiantService service) {

        return args -> {

            if (!service.tousLesEtudiants().isEmpty() || !service.tousCours().isEmpty()) {
                System.out.println("✓ Base de données déjà peuplée (étudiants ou cours existants). Aucune insertion nécessaire.");
                return;
            }

            System.out.println("Première exécution — Création des cours en cours...");
            Cours poo    = service.sauvegarderCours(new Cours("Programmation Orientée Objet", 4));
            Cours algo   = service.sauvegarderCours(new Cours("Algorithmique & Structures de données", 4));
            Cours bd     = service.sauvegarderCours(new Cours("Bases de données relationnelles", 3));
            Cours ml     = service.sauvegarderCours(new Cours("Introduction au Machine Learning", 5));
            Cours reseau = service.sauvegarderCours(new Cours("Réseaux informatiques", 3));
            Cours web    = service.sauvegarderCours(new Cours("Développement Web", 4));

            System.out.println("Inscription des étudiants...");
            Etudiant e1 = service.sauvegarder(new Etudiant("Adjoa", "Mawuli", "mawuli@esgis.org", 20, "IA Big Data"));
            Etudiant e2 = service.sauvegarder(new Etudiant("Kofi", "Ama",   "ama@esgis.org",    19, "IA Big Data"));
            Etudiant e3 = service.sauvegarder(new Etudiant("Mensah", "Koffi", "koffi@uesgis.org", 21, "Développement Applications"));
            Etudiant e4 = service.sauvegarder(new   Etudiant("Abalo", "Yawa",  "yawa@esgis.org",  20, "Développement Applications"));
            Etudiant e5 = service.sauvegarder(new Etudiant("Dodzi", "Kafui", "kafui@esgis.org", 22, "IA Big Data"));
            Etudiant e6 = service.sauvegarder(new Etudiant("" +
                    "Sena", "Akua",   "akua@esgis.org",  18, "Développement Applications"));


            service.inscrire(e1.getId(), poo.getId());
            service.inscrire(e1.getId(), algo.getId());
            service.inscrire(e1.getId(), ml.getId());

            service.inscrire(e2.getId(), poo.getId());
            service.inscrire(e2.getId(), bd.getId());
            service.inscrire(e2.getId(), ml.getId());

            service.inscrire(e3.getId(), poo.getId());
            service.inscrire(e3.getId(), bd.getId());
            service.inscrire(e3.getId(), web.getId());

            service.inscrire(e4.getId(), algo.getId());
            service.inscrire(e4.getId(), web.getId());
            service.inscrire(e4.getId(), reseau.getId());

            service.inscrire(e5.getId(), ml.getId());
            service.inscrire(e5.getId(), algo.getId());

            service.inscrire(e6.getId(), web.getId());
            service.inscrire(e6.getId(), bd.getId());
            service.inscrire(e6.getId(), reseau.getId());

            System.out.println("✓ Félicitations ! "
                + service.tousLesEtudiants().size() + " étudiants et "
                + service.tousCours().size() + " cours ont été injectés dans la base H2.");
        };
    }
}
