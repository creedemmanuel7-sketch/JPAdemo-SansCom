package com.groupe.jpademo.service;

import com.groupe.jpademo.entity.Cours;
import com.groupe.jpademo.entity.Etudiant;
import com.groupe.jpademo.repository.CoursRepository;
import com.groupe.jpademo.repository.EtudiantRepository;

import jakarta.transaction.Transactional;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Map;
import java.util.LinkedHashMap;

@Service
public class EtudiantService {

    @Autowired
    private EtudiantRepository etudiantRepo;

    @Autowired
    private CoursRepository coursRepo;

    @Transactional
    public Etudiant sauvegarder(Etudiant etudiant) {
        return etudiantRepo.save(etudiant);
    }

    public List<Etudiant> tousLesEtudiants() {
        return etudiantRepo.findAll();
    }

    public Etudiant trouverParId(Long id) {

        return etudiantRepo.findById(id)
            .orElseThrow(() -> new RuntimeException("Crash contrôlé : Étudiant introuvable avec l'id = " + id));
    }

    @Transactional
    public Etudiant mettreAJour(Long id, Etudiant donneesEcran) {

        Etudiant e = trouverParId(id);

        e.setNom(donneesEcran.getNom());
        e.setPrenom(donneesEcran.getPrenom());
        e.setEmail(donneesEcran.getEmail());
        e.setAge(donneesEcran.getAge());
        e.setFiliere(donneesEcran.getFiliere());

        return e;
    }

    @Transactional
    public void supprimer(Long id) {
        Etudiant e = trouverParId(id);

        for (Cours c : e.getCours()) {
            c.getEtudiants().remove(e);
        }
        e.getCours().clear();

        etudiantRepo.delete(e);
    }

    @Transactional
    public Etudiant inscrire(Long etudiantId, Long coursId) {

        Etudiant e = trouverParId(etudiantId);
        Cours c = coursRepo.findById(coursId)
            .orElseThrow(() -> new RuntimeException("Cours introuvable, id = " + coursId));

        if (!e.getCours().contains(c)) {

            e.ajouterCours(c);
        }

        return etudiantRepo.save(e);
    }

    @Transactional
    public Etudiant desinscrire(Long etudiantId, Long coursId) {
        Etudiant e = trouverParId(etudiantId);
        Cours c = coursRepo.findById(coursId)
            .orElseThrow(() -> new RuntimeException("Cours introuvable, id = " + coursId));

        e.retirerCours(c);

        return etudiantRepo.save(e);
    }

    public List<Etudiant> rechercherParFiliere(String filiere) {
        return etudiantRepo.findByFiliere(filiere);
    }

    public List<Etudiant> rechercherParNom(String nom) {
        return etudiantRepo.findByNomContainingIgnoreCase(nom);
    }

    public List<Etudiant> etudiantsMajeurs() {
        return etudiantRepo.findByAgeGreaterThan(17);
    }

    public List<Etudiant> etudiantsParCours(Long coursId) {
        return etudiantRepo.findEtudiantsByCours(coursId);
    }

    public Map<String, Long> statistiquesParFiliere() {
        Map<String, Long> stats = new LinkedHashMap<>();
        for (Object[] row : etudiantRepo.countParFiliere()) {
            stats.put((String) row[0], (Long) row[1]);
        }
        return stats;
    }

    public boolean emailExisteDeja(String email) {
        return etudiantRepo.existsByEmail(email);
    }

    public boolean emailUtiliseParAutre(String email, Long id) {
        return etudiantRepo.existsByEmailAndIdNot(email, id);
    }

    public List<Cours> tousCours() {
        return coursRepo.findAll();
    }

    @Transactional
    public Cours sauvegarderCours(Cours cours) {
        return coursRepo.save(cours);
    }

    public Cours trouverCoursParId(Long id) {
        return coursRepo.findById(id)
            .orElseThrow(() -> new RuntimeException("Cours introuvable, id = " + id));
    }

    @Transactional
    public void supprimerCours(Long id) {
        coursRepo.deleteById(id);
    }
}
