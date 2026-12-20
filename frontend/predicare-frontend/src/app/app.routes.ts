import { Routes } from '@angular/router';
import { Accueil } from './pages/accueil/accueil';
import { Historique } from './pages/historique/historique';
import { Formulaire } from './pages/formulaire/formulaire';
import { Resultat } from './pages/resultat/resultat';

export const routes: Routes = [
  {
    path: '',
    component: Accueil
  },
  {
    path: 'analyse',
    component: Formulaire
  },
  {
    path: 'resultat/:id',
    component: Resultat
  },
  {
    path: 'historique',
    component: Historique
  },
  {
    path: '**',
    redirectTo: ''
  }
];
