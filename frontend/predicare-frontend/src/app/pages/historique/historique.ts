import { DatePipe, DecimalPipe } from '@angular/common';
import { HttpErrorResponse } from '@angular/common/http';
import { ChangeDetectorRef, Component, OnInit, inject } from '@angular/core';
import { RouterLink } from '@angular/router';
import { catchError, forkJoin, map, of } from 'rxjs';

import { Analyse, DonneesConsultees } from '../../models/api.models';
import { ApiService, messageErreur } from '../../services/api.service';
import { SuiviAnalysesService } from '../../services/suivi-analyses.service';

interface LigneHistorique {
  donneesId: number;
  analyse: Analyse;
  donnees: DonneesConsultees;
}

type Chargement =
  | { ok: true; ligne: LigneHistorique }
  | { ok: false; donneesId: number; erreur: unknown };

@Component({
  selector: 'app-historique',
  standalone: true,
  imports: [RouterLink, DatePipe, DecimalPipe],
  templateUrl: './historique.html',
  styleUrl: './historique.css'
})
export class Historique implements OnInit {

  private readonly api = inject(ApiService);
  private readonly suivi = inject(SuiviAnalysesService);
  private readonly cdr = inject(ChangeDetectorRef);

  chargement = true;
  erreur = '';
  lignes: LigneHistorique[] = [];

  ngOnInit(): void {
    const ids = this.suivi.lister();

    if (ids.length === 0) {
      this.chargement = false;
      return;
    }

    forkJoin(ids.map((id) => this.charger(id))).subscribe((resultats) => {
      const lignes: LigneHistorique[] = [];
      let probleme: unknown = null;

      for (const resultat of resultats) {
        if (resultat.ok) {
          lignes.push(resultat.ligne);
        } else if (resultat.erreur instanceof HttpErrorResponse && resultat.erreur.status === 404) {
          this.suivi.retirer(resultat.donneesId); // l'analyse n'existe plus côté serveur
        } else {
          probleme = resultat.erreur; // serveur injoignable : on garde l'identifiant
        }
      }

      this.lignes = lignes;
      this.erreur = probleme ? messageErreur(probleme) : '';
      this.chargement = false;
      this.cdr.markForCheck();
    });
  }

  retirer(donneesId: number): void {
    this.suivi.retirer(donneesId);
    this.lignes = this.lignes.filter((ligne) => ligne.donneesId !== donneesId);
  }

  vider(): void {
    this.suivi.vider();
    this.lignes = [];
    this.erreur = '';
  }

  pourcentage(probabilite: number): number {
    return probabilite * 100;
  }

  libelleSexe(sexe: string | null): string {
    return sexe === 'Female' ? 'Femme' : sexe === 'Male' ? 'Homme' : '—';
  }

  // Une requête par analyse ; une erreur isolée n'empêche pas d'afficher les autres
  private charger(donneesId: number) {
    return forkJoin({
      historique: this.api.historique(donneesId),
      donnees: this.api.consulterDonnees(donneesId)
    }).pipe(
      map(({ historique, donnees }): Chargement => {
        const analyse = historique.historique[0];
        return analyse
          ? { ok: true, ligne: { donneesId, analyse, donnees } }
          : { ok: false, donneesId, erreur: new HttpErrorResponse({ status: 404 }) };
      }),
      catchError((erreur) => of<Chargement>({ ok: false, donneesId, erreur }))
    );
  }

}
