import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable, map, switchMap } from 'rxjs';

import { API_URL } from '../config/api.config';
import {
  Analyse,
  AnalyseReponse,
  DonneesConsultees,
  DonneesMedicales,
  EnregistrementReponse,
  ExtractionReponse,
  HistoriqueReponse,
  ModificationReponse,
  ValidationReponse,
} from '../models/api.models';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly http = inject(HttpClient);

  /** Envoie un PDF ou une image et récupère les valeurs lues dans le document. */
  extraireDocument(fichier: File): Observable<ExtractionReponse> {
    const formulaire = new FormData();
    formulaire.append('fichier', fichier); // le nom « fichier » est celui attendu par FastAPI
    return this.http.post<ExtractionReponse>(`${API_URL}/documents/extraire`, formulaire);
  }

  enregistrerDonnees(donnees: DonneesMedicales, documentId: number | null): Observable<EnregistrementReponse> {
    return this.http.post<EnregistrementReponse>(`${API_URL}/donnees`, { ...donnees, document_id: documentId });
  }

  /** Attention : l'API crée une nouvelle ligne. Utiliser nouveau_donnees_id pour la suite. */
  modifierDonnees(donneesId: number, donnees: DonneesMedicales): Observable<ModificationReponse> {
    return this.http.put<ModificationReponse>(`${API_URL}/donnees/${donneesId}`, donnees);
  }

  validerDonnees(donneesId: number): Observable<ValidationReponse> {
    return this.http.post<ValidationReponse>(`${API_URL}/donnees/${donneesId}/valider`, {});
  }

  lancerAnalyse(donneesId: number): Observable<AnalyseReponse> {
    return this.http.post<AnalyseReponse>(`${API_URL}/analyses/${donneesId}`, {});
  }

  consulterDonnees(donneesId: number): Observable<DonneesConsultees> {
    return this.http.get<DonneesConsultees>(`${API_URL}/donnees/${donneesId}`);
  }

  historique(donneesId: number): Observable<HistoriqueReponse> {
    return this.http.get<HistoriqueReponse>(`${API_URL}/analyses/historique/${donneesId}`);
  }

  /**
   * Parcours complet du formulaire : enregistrer, valider, puis analyser.
   * L'API exige cet ordre (une analyse refuse des données non validées).
   */
  analyserProfil(
    donnees: DonneesMedicales,
    documentId: number | null,
  ): Observable<{ donneesId: number; analyse: Analyse }> {
    return this.enregistrerDonnees(donnees, documentId).pipe(
      switchMap(({ donnees_id }) => this.validerDonnees(donnees_id).pipe(map(() => donnees_id))),
      switchMap((donneesId) =>
        this.lancerAnalyse(donneesId).pipe(map((reponse) => ({ donneesId, analyse: reponse.analyse }))),
      ),
    );
  }
}

/** Transforme une erreur HTTP en message lisible pour l'utilisateur. */
export function messageErreur(erreur: unknown): string {
  if (!(erreur instanceof HttpErrorResponse)) {
    return 'Une erreur inattendue est survenue.';
  }
  if (erreur.status === 0) {
    return "Impossible de joindre le serveur. Vérifiez que l'API est démarrée.";
  }
  const detail = erreur.error?.detail;
  if (typeof detail === 'string') {
    return detail; // message déjà rédigé côté FastAPI
  }
  if (Array.isArray(detail)) {
    return 'Certaines valeurs sont invalides. Vérifiez les champs saisis.';
  }
  return 'Une erreur est survenue. Veuillez réessayer.';
}