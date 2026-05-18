package com.groupe.jpademo.repository;

import com.groupe.jpademo.entity.Etudiant;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository

public interface EtudiantRepository extends JpaRepository<Etudiant, Long> {

    List<Etudiant> findByFiliere(String filiere);

    List<Etudiant> findByAgeGreaterThan(int age);

    List<Etudiant> findByNomContainingIgnoreCase(String nom);

    Optional<Etudiant> findByEmail(String email);

    long countByFiliere(String filiere);

    @Query("SELECT e FROM Etudiant e JOIN e.cours c WHERE c.id = :coursId ORDER BY e.nom")
    List<Etudiant> findEtudiantsByCours(@Param("coursId") Long coursId);

    @Query("SELECT e.filiere, COUNT(e) FROM Etudiant e GROUP BY e.filiere ORDER BY COUNT(e) DESC")
    List<Object[]> countParFiliere();

    boolean existsByEmail(String email);

    boolean existsByEmailAndIdNot(String email, Long id);
}
