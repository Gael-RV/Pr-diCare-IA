import { provideHttpClient } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { Historique } from './historique';

describe('Historique', () => {
  beforeEach(async () => {
    localStorage.clear();
    await TestBed.configureTestingModule({
      imports: [Historique],
      providers: [provideRouter([]), provideHttpClient()]
    }).compileComponents();
  });

  it('should create', () => {
    const fixture = TestBed.createComponent(Historique);
    expect(fixture.componentInstance).toBeTruthy();
  });

  it('affiche une liste vide quand aucune analyse n’est enregistrée', () => {
    const composant = TestBed.createComponent(Historique).componentInstance;

    composant.ngOnInit();

    expect(composant.chargement).toBe(false);
    expect(composant.lignes).toEqual([]);
  });
});
