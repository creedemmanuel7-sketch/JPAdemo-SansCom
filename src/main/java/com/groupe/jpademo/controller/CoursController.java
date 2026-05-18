package com.groupe.jpademo.controller;

import com.groupe.jpademo.entity.Cours;
import com.groupe.jpademo.service.EtudiantService;

import jakarta.validation.Valid;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

@Controller

@RequestMapping("/cours")
public class CoursController {

    @Autowired
    private EtudiantService service;

    @GetMapping
    public String liste(Model model) {

        model.addAttribute("cours", service.tousCours());

        return "cours/liste";
    }

    @GetMapping("/nouveau")
    public String formulaire(Model model) {

        model.addAttribute("cours", new Cours());
        model.addAttribute("action", "Créer");
        return "cours/formulaire";
    }

    @PostMapping("/nouveau")
    public String creer(
            @Valid @ModelAttribute Cours cours,
            BindingResult result,
            Model model,
            RedirectAttributes redirect) {

        if (result.hasErrors()) {

            model.addAttribute("action", "Créer");
            return "cours/formulaire";
        }

        service.sauvegarderCours(cours);

        redirect.addFlashAttribute("succes", "Cours « " + cours.getIntitule() + " » créé !");

        return "redirect:/cours";
    }

    @GetMapping("/{id}/modifier")
    public String formulaireModif(@PathVariable Long id, Model model) {

        model.addAttribute("cours", service.trouverCoursParId(id));
        model.addAttribute("action", "Modifier");
        return "cours/formulaire";
    }

    @PostMapping("/{id}/modifier")
    public String modifier(
            @PathVariable Long id,
            @Valid @ModelAttribute Cours donneesEcran,
            BindingResult result,
            Model model,
            RedirectAttributes redirect) {

        if (result.hasErrors()) {
            model.addAttribute("action", "Modifier");
            return "cours/formulaire";
        }

        Cours coursExistant = service.trouverCoursParId(id);

        coursExistant.setIntitule(donneesEcran.getIntitule());
        coursExistant.setCredits(donneesEcran.getCredits());

        service.sauvegarderCours(coursExistant);

        redirect.addFlashAttribute("succes", "Cours mis à jour !");
        return "redirect:/cours";
    }

    @PostMapping("/{id}/supprimer")
    public String supprimer(@PathVariable Long id, RedirectAttributes redirect) {

        service.supprimerCours(id);

        redirect.addFlashAttribute("succes", "Cours supprimé de la base.");
        return "redirect:/cours";
    }
}
