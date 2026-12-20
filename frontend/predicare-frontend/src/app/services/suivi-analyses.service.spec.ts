import { TestBed } from '@angular/core/testing';
import { SuiviAnalysesService } from './suivi-analyses.service';

describe('SuiviAnalysesService', () => {
  let service: SuiviAnalysesService;

  beforeEach(() => {
    localStorage.clear();
    service = TestBed.inject(SuiviAnalysesService);
  });

  it('garde la plus récente en premier, sans doublon', () => {
    service.ajouter(1);
    service.ajouter(2);
    service.ajouter(1);

    expect(service.lister()).toEqual([1, 2]);
  });

  it('retire une analyse et vide la liste', () => {
    service.ajouter(1);
    service.ajouter(2);

    service.retirer(1);
    expect(service.lister()).toEqual([2]);

    service.vider();
    expect(service.lister()).toEqual([]);
  });

  it('limite la liste à 20 analyses', () => {
    for (let id = 1; id <= 25; id++) {
      service.ajouter(id);
    }

    expect(service.lister().length).toBe(20);
    expect(service.lister()[0]).toBe(25);
  });

  it('ignore un contenu corrompu', () => {
    localStorage.setItem('predicare.analyses', '{pas du json');
    expect(service.lister()).toEqual([]);

    localStorage.setItem('predicare.analyses', JSON.stringify([1, 'x', null, 3]));
    expect(service.lister()).toEqual([1, 3]);
  });
});
