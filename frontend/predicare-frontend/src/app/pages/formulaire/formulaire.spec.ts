import { provideHttpClient } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { Formulaire } from './formulaire';

describe('Formulaire', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Formulaire],
      providers: [provideRouter([]), provideHttpClient()]
    }).compileComponents();
  });

  it('should create', () => {
    const fixture = TestBed.createComponent(Formulaire);
    expect(fixture.componentInstance).toBeTruthy();
  });

  it('refuse de passer à l’étape 2 sans âge ni sexe', () => {
    const composant = TestBed.createComponent(Formulaire).componentInstance;

    composant.continuer();

    expect(composant.etapeActuelle).toBe(1);
    expect(composant.erreur).not.toBe('');
  });

  it('passe à l’étape 2 quand le profil est complet', () => {
    const composant = TestBed.createComponent(Formulaire).componentInstance;
    composant.age = 40;
    composant.sexe = 'Female';

    composant.continuer();

    expect(composant.etapeActuelle).toBe(2);
    expect(composant.erreur).toBe('');
  });
});
