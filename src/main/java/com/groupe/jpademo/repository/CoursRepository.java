package com.groupe.jpademo.repository;

import com.groupe.jpademo.entity.Cours;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository

public interface CoursRepository extends JpaRepository<Cours, Long> {

    List<Cours> findByCredits(int credits);

    List<Cours> findByIntituleContainingIgnoreCase(String mot);

    @Query("SELECT DISTINCT c FROM Cours c JOIN c.etudiants e")
    List<Cours> findCoursAvecEtudiants();
}
