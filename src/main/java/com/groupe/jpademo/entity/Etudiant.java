package com.groupe.jpademo.entity;

import jakarta.persistence.*;

import jakarta.validation.constraints.*;

import java.util.ArrayList;
import java.util.List;

@Entity

@Table(name = "etudiants")

@NamedQuery(
    name  = "Etudiant.findByFiliere",
    query = "SELECT e FROM Etudiant e WHERE e.filiere = :filiere ORDER BY e.nom"
)
public class Etudiant {

    @Id

    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @NotBlank(message = "Le nom est obligatoire")

    @Column(nullable = false, length = 100)
    private String nom;

    @NotBlank(message = "Le prénom est obligatoire")
    @Column(nullable = false, length = 100)
    private String prenom;

    @NotBlank(message = "L'email est obligatoire")
    @Email(message = "Le format doit être un email valide")
    @Pattern(regexp = "^[a-zA-Z0-9_+&*-]+(?:\\.[a-zA-Z0-9_+&*-]+)*@(?:[a-zA-Z0-9-]+\\.)+[a-zA-Z]{2,7}$",
             message = "L'email doit contenir un point (Ex: nom@domaine.com)")

    @Column(unique = true, nullable = false)
    private String email;

    @Min(value = 15, message = "Age minimum : 15 ans")
    @Max(value = 80, message = "Age maximum : 80 ans")
    @Column(nullable = false)
    private int age;

    @NotBlank(message = "La filière est obligatoire")
    private String filiere;

    @ManyToMany(
        cascade = {CascadeType.PERSIST, CascadeType.MERGE},
        fetch   = FetchType.LAZY
    )
    @JoinTable(
        name               = "inscriptions",
        joinColumns        = @JoinColumn(name = "etudiant_id"),
        inverseJoinColumns = @JoinColumn(name = "cours_id")
    )
    private List<Cours> cours = new ArrayList<>();

    public Etudiant() {}

    public Etudiant(String nom, String prenom, String email, int age, String filiere) {
        this.nom     = nom;
        this.prenom  = prenom;
        this.email   = email;
        this.age     = age;
        this.filiere = filiere;
    }

    public void ajouterCours(Cours c) {
        this.cours.add(c);

        c.getEtudiants().add(this);
    }

    public void retirerCours(Cours c) {
        this.cours.remove(c);
        c.getEtudiants().remove(this);
    }

    public Long getId()               { return id; }

    public String getNom()            { return nom; }
    public void setNom(String n)      { this.nom = n; }

    public String getPrenom()         { return prenom; }
    public void setPrenom(String p)   { this.prenom = p; }

    public String getEmail()          { return email; }
    public void setEmail(String e)    { this.email = e; }

    public int getAge()               { return age; }
    public void setAge(int a)         { this.age = a; }

    public String getFiliere()        { return filiere; }
    public void setFiliere(String f)  { this.filiere = f; }

    public List<Cours> getCours()     { return cours; }
    public void setCours(List<Cours> c) { this.cours = c; }

    @Override
    public String toString() {
        return "Etudiant{id=" + id + ", nom='" + nom + "', prenom='" + prenom + "', filiere='" + filiere + "'}";
    }
}
