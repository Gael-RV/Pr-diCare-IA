import { TestBed } from '@angular/core/testing';
import { Router, provideRouter } from '@angular/router';
import { Accueil } from './accueil';

describe('Accueil', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Accueil],
      providers: [provideRouter([])]
    }).compileComponents();
  });

  it('should create', () => {
    const fixture = TestBed.createComponent(Accueil);
    expect(fixture.componentInstance).toBeTruthy();
  });

  it('ouvre le formulaire au clic sur « Analyser »', () => {
    const fixture = TestBed.createComponent(Accueil);
    const navigate = vi.spyOn(TestBed.inject(Router), 'navigate').mockResolvedValue(true);

    fixture.componentInstance.commencerAnalyse();

    expect(navigate).toHaveBeenCalledWith(['/analyse']);
  });
});
