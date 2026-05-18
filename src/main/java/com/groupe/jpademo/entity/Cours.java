package com.groupe.jpademo.entity;

import jakarta.persistence.*;

import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;

import java.util.ArrayList;
import java.util.List;

@Entity

@Table(name = "cours")
public class Cours {

    @Id

    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @NotBlank(message = "L'intitulé est obligatoire")

    @Column(nullable = false, length = 200)
    private String intitule;

    @Min(value = 1, message = "Minimum 1 crédit")
    @Column(nullable = false)
    private int credits;

    @ManyToMany(mappedBy = "cours")
    private List<Etudiant> etudiants = new ArrayList<>();

    public Cours() {}

    public Cours(String intitule, int credits) {
        this.intitule = intitule;
        this.credits  = credits;
    }

    public Long getId()               { return id; }

    public String getIntitule()       { return intitule; }
    public void setIntitule(String i) { this.intitule = i; }

    public int getCredits()           { return credits; }
    public void setCredits(int c)     { this.credits = c; }

    public List<Etudiant> getEtudiants() { return etudiants; }

    @Override
    public String toString() {
        return "Cours{id=" + id + ", intitule='" + intitule + "', credits=" + credits + "}";
    }
}
