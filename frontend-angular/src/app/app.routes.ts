import { Routes } from '@angular/router';
import { Conciertos } from './conciertos/conciertos';
import { RegistroReserva } from './registro-reserva/registro-reserva';

export const routes: Routes = [
  { path: 'conciertos', component: Conciertos },
  { path: 'registro-reserva/:id', component: RegistroReserva },
];
