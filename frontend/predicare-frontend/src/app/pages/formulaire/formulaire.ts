import { ChangeDetectorRef, Component, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';

import { DonneesMedicales } from '../../models/api.models';
import { ApiService, messageErreur } from '../../services/api.service';
import { SuiviAnalysesService } from '../../services/suivi-analyses.service';

const TAILLE_MAX = 10 * 1024 * 1024; // même limite que l'API : 10 Mo

@Component({
  selector: 'app-formulaire',
  standalone: true,
  imports: [FormsModule, RouterLink],
  templateUrl: './formulaire.html',
  styleUrl: './formulaire.css'
})
export class Formulaire {

  private readonly api = inject(ApiService);
  private readonly router = inject(Router);
  private readonly suivi = inject(SuiviAnalysesService);
  private readonly cdr = inject(ChangeDetectorRef);

  // Navigation
  etapeActuelle = 1;
  erreur = '';

  // Étape 1 : Profil personnel
  age: number | null = null;
  sexe = '';
  fichier: File | null = null;

  // Étape 2 : Antécédents médicaux
  hypertension: number | null = null;
  heartDisease: number | null = null;
  smokingHistory = '';

  // Étape 3 : Mesures médicales
  bmi: number | null = null;
  hba1c: number | null = null;
  glucose: number | null = null;

  // Communication avec l'API
  documentId: number | null = null;
  extractionEnCours = false;
  messageExtraction = '';
  envoiEnCours = false;

  // Sélection du document
  selectionnerFichier(event: Event): void {
    const input = event.target as HTMLInputElement;
    const fichier = input.files?.[0];

    if (!fichier) return;

    const formatsAutorises = [
      'application/pdf',
      'image/jpeg',
      'image/png'
    ];

    if (!formatsAutorises.includes(fichier.type)) {
      this.erreur = 'Format non accepté. Utilisez un PDF, JPG ou PNG.';
      input.value = '';
      this.fichier = null;
      return;
    }

    if (fichier.size > TAILLE_MAX) {
      this.erreur = 'Le fichier dépasse la limite de 10 Mo.';
      input.value = '';
      this.fichier = null;
      return;
    }

    this.erreur = '';
    this.fichier = fichier;
    this.lireDocument(fichier);
  }

  supprimerFichier(): void {
    this.fichier = null;
    this.documentId = null; // les données ne seront plus rattachées à ce document
    this.messageExtraction = '';

    const input = document.getElementById('documentInput') as HTMLInputElement;

    if (input) {
      input.value = '';
    }
  }

  // Envoie le document à l'API et préremplit le formulaire avec les valeurs lues
  private lireDocument(fichier: File): void {
    this.extractionEnCours = true;
    this.messageExtraction = '';

    this.api.extraireDocument(fichier).subscribe({
      next: (reponse) => {
        this.documentId = reponse.document_id;
        const d = reponse.donnees_extraites;

        // On ne remplit que les valeurs réellement trouvées dans le document.
        if (d.age !== null) this.age = d.age;
        if (d.gender === 'Female' || d.gender === 'Male') this.sexe = d.gender;
        if (d.hypertension !== null) this.hypertension = d.hypertension;
        if (d.heart_disease !== null) this.heartDisease = d.heart_disease;
        if (d.smoking_history) this.smokingHistory = d.smoking_history;
        if (d.bmi !== null) this.bmi = d.bmi;
        if (d.HbA1c_level !== null) this.hba1c = d.HbA1c_level;
        if (d.blood_glucose_level !== null) this.glucose = d.blood_glucose_level;

        // L'API ne sait lire que ces quatre valeurs dans un document.
        const trouvees = [d.age, d.bmi, d.HbA1c_level, d.blood_glucose_level]
          .filter((valeur) => valeur !== null).length;

        this.messageExtraction = trouvees > 0
          ? `${trouvees} valeur${trouvees > 1 ? 's' : ''} lue${trouvees > 1 ? 's' : ''} dans le document. Vérifiez-les aux étapes suivantes.`
          : 'Aucune valeur n’a pu être lue automatiquement. Vous pouvez tout saisir à la main.';

        this.extractionEnCours = false;
        this.cdr.markForCheck();
      },
      error: (erreur) => {
        this.fichier = null;
        this.documentId = null;
        this.erreur = messageErreur(erreur);
        this.extractionEnCours = false;
        this.cdr.markForCheck();
      }
    });
  }

  // Validation de chaque étape
  validerEtape(): boolean {
    this.erreur = '';

    if (this.etapeActuelle === 1) {

      if (this.age === null || this.age < 1 || this.age > 120) {
        this.erreur = 'Veuillez saisir un âge valide.';
        return false;
      }

      if (!this.sexe) {
        this.erreur = 'Veuillez sélectionner votre sexe.';
        return false;
      }
    }

    if (this.etapeActuelle === 2) {

      if (this.hypertension === null) {
        this.erreur = 'Veuillez répondre à la question sur l’hypertension.';
        return false;
      }

      if (this.heartDisease === null) {
        this.erreur = 'Veuillez répondre à la question sur les maladies cardiaques.';
        return false;
      }

      if (!this.smokingHistory) {
        this.erreur = 'Veuillez sélectionner votre situation concernant le tabac.';
        return false;
      }
    }

    if (this.etapeActuelle === 3) {

      if (this.bmi === null || this.bmi <= 0) {
        this.erreur = 'Veuillez saisir un IMC valide.';
        return false;
      }

      if (this.hba1c === null || this.hba1c <= 0) {
        this.erreur = 'Veuillez saisir un taux HbA1c valide.';
        return false;
      }

      if (this.glucose === null || this.glucose <= 0) {
        this.erreur = 'Veuillez saisir une glycémie valide.';
        return false;
      }
    }

    return true;
  }

  // Étape suivante
  continuer(): void {
    if (this.envoiEnCours || this.extractionEnCours) {
      return;
    }

    if (!this.validerEtape()) {
      return;
    }

    if (this.etapeActuelle < 3) {
      this.etapeActuelle++;
      this.erreur = '';
    } else {
      this.terminerAnalyse();
    }
  }

  // Étape précédente
  precedent(): void {
    if (this.etapeActuelle > 1) {
      this.etapeActuelle--;
      this.erreur = '';
    }
  }

  // Fin du formulaire : enregistrement, validation et analyse via l'API
  terminerAnalyse(): void {

    const donnees: DonneesMedicales = {
      age: this.age,
      gender: this.sexe,
      hypertension: this.hypertension,
      heart_disease: this.heartDisease,
      smoking_history: this.smokingHistory,
      bmi: this.bmi,
      HbA1c_level: this.hba1c,
      blood_glucose_level: this.glucose
    };

    this.envoiEnCours = true;

    this.api.analyserProfil(donnees, this.documentId).subscribe({
      next: ({ donneesId }) => {
        this.suivi.ajouter(donneesId);
        this.router.navigate(['/resultat', donneesId]);
      },
      error: (erreur) => {
        this.erreur = messageErreur(erreur);
        this.envoiEnCours = false;
        this.cdr.markForCheck();
      }
    });
  }

}
