import { provideHttpClient } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { Resultat } from './resultat';

describe('Resultat', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Resultat],
      providers: [provideRouter([]), provideHttpClient()]
    }).compileComponents();
  });

  it('should create', () => {
    const fixture = TestBed.createComponent(Resultat);
    expect(fixture.componentInstance).toBeTruthy();
  });

  it('affiche un message si l’identifiant est invalide', () => {
    const composant = TestBed.createComponent(Resultat).componentInstance;

    composant.ngOnInit();

    expect(composant.erreur).toBe('Identifiant de résultat invalide.');
    expect(composant.chargement).toBe(false);
  });
});
