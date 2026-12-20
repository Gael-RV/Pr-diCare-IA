import { Injectable } from '@angular/core';

const CLE = 'predicare.analyses';
const MAX_ANALYSES = 20;

/**
 * Garde en mémoire, dans ce navigateur, les identifiants des analyses déjà faites.
 * L'API n'a pas de comptes : c'est ce qui permet d'afficher une liste des anciens résultats.
 * Seuls les identifiants sont stockés, jamais les valeurs médicales.
 */
@Injectable({ providedIn: 'root' })
export class SuiviAnalysesService {

  /** Identifiants des analyses, la plus récente en premier. */
  lister(): number[] {
    try {
      const brut = localStorage.getItem(CLE);
      const valeurs: unknown = brut ? JSON.parse(brut) : [];
      return Array.isArray(valeurs)
        ? valeurs.filter((v): v is number => Number.isInteger(v))
        : [];
    } catch {
      return [];
    }
  }

  ajouter(donneesId: number): void {
    const liste = [donneesId, ...this.lister().filter((id) => id !== donneesId)];
    this.ecrire(liste.slice(0, MAX_ANALYSES));
  }

  retirer(donneesId: number): void {
    this.ecrire(this.lister().filter((id) => id !== donneesId));
  }

  vider(): void {
    this.ecrire([]);
  }

  private ecrire(liste: number[]): void {
    try {
      localStorage.setItem(CLE, JSON.stringify(liste));
    } catch {
      // stockage indisponible (navigation privée, quota) : la liste ne sera simplement pas conservée
    }
  }
}
