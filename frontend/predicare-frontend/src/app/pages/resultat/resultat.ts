import { DatePipe, DecimalPipe } from '@angular/common';
import { ChangeDetectorRef, Component, OnInit, inject } from '@angular/core';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { forkJoin } from 'rxjs';

import { Analyse, DonneesConsultees } from '../../models/api.models';
import { ApiService, messageErreur } from '../../services/api.service';

@Component({
  selector: 'app-resultat',
  standalone: true,
  imports: [RouterLink, DecimalPipe, DatePipe],
  templateUrl: './resultat.html',
  styleUrl: './resultat.css'
})
export class Resultat implements OnInit {

  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly cdr = inject(ChangeDetectorRef);

  chargement = true;
  erreur = '';
  analyse: Analyse | null = null;
  donnees: DonneesConsultees | null = null;

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));

    if (!Number.isInteger(id) || id <= 0) {
      this.chargement = false;
      this.erreur = 'Identifiant de résultat invalide.';
      return;
    }

    forkJoin({
      historique: this.api.historique(id),
      donnees: this.api.consulterDonnees(id)
    }).subscribe({
      next: ({ historique, donnees }) => {
        this.analyse = historique.historique[0] ?? null; // la plus récente
        this.donnees = donnees;

        if (!this.analyse) {
          this.erreur = 'Aucune analyse n’est enregistrée pour ces données.';
        }

        this.chargement = false;
        this.cdr.markForCheck();
      },
      error: (erreur) => {
        this.erreur = messageErreur(erreur);
        this.chargement = false;
        this.cdr.markForCheck();
      }
    });
  }

  // L'API renvoie des probabilités entre 0 et 1
  get pourcentageClasse0(): number {
    return (this.analyse?.probabilite_classe_0 ?? 0) * 100;
  }

  get pourcentageClasse1(): number {
    return (this.analyse?.probabilite_classe_1 ?? 0) * 100;
  }

  libelleSexe(sexe: string | null): string {
    return sexe === 'Female' ? 'Femme' : sexe === 'Male' ? 'Homme' : '—';
  }

  libelleTabac(valeur: string | null): string {
    const libelles: Record<string, string> = {
      'never': 'Jamais fumé',
      'former': 'Ancien fumeur',
      'current': 'Fumeur actuel',
      'ever': 'A déjà fumé',
      'not current': 'Ne fume pas actuellement',
      'No Info': 'Non renseigné'
    };

    return valeur ? (libelles[valeur] ?? valeur) : '—';
  }

  libelleOuiNon(valeur: number | null): string {
    return valeur === 1 ? 'Oui' : valeur === 0 ? 'Non' : '—';
  }

}
