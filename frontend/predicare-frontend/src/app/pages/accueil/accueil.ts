import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { MatButtonModule } from '@angular/material/button';

@Component({
  selector: 'app-accueil',
  standalone: true,
  imports: [MatButtonModule],
  templateUrl: './accueil.html',
  styleUrl: './accueil.css'
})
export class Accueil {

  constructor(private router: Router) {}

  commencerAnalyse(): void {
    this.router.navigate(['/analyse']);
  }
}
