package com.groupe.jpademo.controller;

import com.groupe.jpademo.entity.Cours;
import com.groupe.jpademo.entity.Etudiant;
import com.groupe.jpademo.service.EtudiantService;

import jakarta.validation.Valid;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.util.ArrayList;
import java.util.List;

@Controller

@RequestMapping("/etudiants")
public class EtudiantController {

    @Autowired
    private EtudiantService service;

    @GetMapping
    public String liste(
            @RequestParam(required = false) String recherche,
            @RequestParam(required = false) String filiere,
            Model model) {

        List<Etudiant> etudiants;

        if (recherche != null && !recherche.isBlank()) {
            etudiants = service.rechercherParNom(recherche);
            model.addAttribute("recherche", recherche);

        } else if (filiere != null && !filiere.isBlank()) {
            etudiants = service.rechercherParFiliere(filiere);
            model.addAttribute("filiereActive", filiere);

        } else {
            etudiants = service.tousLesEtudiants();
        }

        model.addAttribute("etudiants", etudiants);
        model.addAttribute("stats", service.statistiquesParFiliere());
        model.addAttribute("totalEtudiants", service.tousLesEtudiants().size());

        return "etudiants/liste";
    }

    @GetMapping("/{id}")
    public String detail(@PathVariable Long id, Model model) {

        Etudiant e = service.trouverParId(id);
        model.addAttribute("etudiant", e);

        List<Cours> tousLesCours = new ArrayList<>(service.tousCours());

        tousLesCours.removeAll(new ArrayList<>(e.getCours()));

        model.addAttribute("coursDisponibles", tousLesCours);

        return "etudiants/detail";
    }

    @GetMapping("/nouveau")
    public String formulaireCreation(Model model) {

        model.addAttribute("etudiant", new Etudiant());
        model.addAttribute("action", "Créer");
        return "etudiants/formulaire";
    }

    @PostMapping("/nouveau")
    public String creer(
            @Valid @ModelAttribute Etudiant etudiant,
            BindingResult result,
            Model model,
            RedirectAttributes redirect) {

        if (service.emailExisteDeja(etudiant.getEmail())) {

            result.rejectValue("email", "error.user", "Cet email est déjà utilisé par un autre étudiant !");
        }

        if (result.hasErrors()) {
            model.addAttribute("action", "Créer");

            return "etudiants/formulaire";
        }

        service.sauvegarder(etudiant);

        redirect.addFlashAttribute("succes", "Étudiant « " + etudiant.getPrenom() + " " + etudiant.getNom() + " » créé avec succès !");

        return "redirect:/etudiants";
    }

    @GetMapping("/{id}/modifier")
    public String formulaireModification(@PathVariable Long id, Model model) {
        model.addAttribute("etudiant", service.trouverParId(id));
        model.addAttribute("action", "Modifier");
        return "etudiants/formulaire";
    }

    @PostMapping("/{id}/modifier")
    public String modifier(
            @PathVariable Long id,
            @Valid @ModelAttribute Etudiant donneesEcran,
            BindingResult result,
            Model model,
            RedirectAttributes redirect) {

        if (service.emailUtiliseParAutre(donneesEcran.getEmail(), id)) {
            result.rejectValue("email", "error.user", "Cet email est déjà pris par quelqu'un d'autre !");
        }

        if (result.hasErrors()) {
            model.addAttribute("action", "Modifier");
            return "etudiants/formulaire";
        }

        service.mettreAJour(id, donneesEcran);

        redirect.addFlashAttribute("succes", "Étudiant mis à jour avec succès dans la base !");

        return "redirect:/etudiants/" + id;
    }

    @PostMapping("/{id}/supprimer")
    public String supprimer(@PathVariable Long id, RedirectAttributes redirect) {
        Etudiant e = service.trouverParId(id);
        String nom = e.getPrenom() + " " + e.getNom();

        service.supprimer(id);

        redirect.addFlashAttribute("succes", "Étudiant « " + nom + " » effacé des registres de l'Université.");
        return "redirect:/etudiants";
    }

    @PostMapping("/{etudiantId}/inscrire/{coursId}")
    public String inscrire(@PathVariable Long etudiantId, @PathVariable Long coursId, RedirectAttributes redirect) {

        service.inscrire(etudiantId, coursId);

        redirect.addFlashAttribute("succes", "Inscription confirmée dans la base !");

        return "redirect:/etudiants/" + etudiantId;
    }

    @PostMapping("/{etudiantId}/desinscrire/{coursId}")
    public String desinscrire(@PathVariable Long etudiantId, @PathVariable Long coursId, RedirectAttributes redirect) {
        service.desinscrire(etudiantId, coursId);
        redirect.addFlashAttribute("succes", "Désinscription effectuée de la table d'association.");
        return "redirect:/etudiants/" + etudiantId;
    }

    @GetMapping("/requetes")
    public String pageRequetes(
            @RequestParam(required = false) String type,
            @RequestParam(required = false, defaultValue = "17") int age,
            @RequestParam(required = false) Long coursId,
            Model model) {

        model.addAttribute("tousCours", service.tousCours());
        model.addAttribute("age", age);
        model.addAttribute("type", type);

        if ("majeurs".equals(type)) {

            model.addAttribute("resultats", service.etudiantsMajeurs());
            model.addAttribute("titreResultat", "Étudiants de plus de 17 ans");

        } else if ("parCours".equals(type) && coursId != null) {

            model.addAttribute("resultats", service.etudiantsParCours(coursId));
            Cours c = service.trouverCoursParId(coursId);
            model.addAttribute("titreResultat", "Étudiants inscrits à : " + c.getIntitule());
            model.addAttribute("coursSelectionne", coursId);

        } else if ("stats".equals(type)) {

            model.addAttribute("statsFiliere", service.statistiquesParFiliere());
            model.addAttribute("titreResultat", "Tableau de statistiques H2 par filière");
        }

        return "etudiants/requetes";
    }
}
