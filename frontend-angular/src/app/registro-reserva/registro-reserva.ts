import { Component, inject, signal } from '@angular/core';
import { HttpErrorResponse } from '@angular/common/http';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';
import { Concierto } from '../model/concierto';
import { Reserva } from '../model/reserva';
import { ServicioConciertos } from '../servicio-conciertos';

@Component({
  imports: [FormsModule],
  selector: 'app-registro-reserva',
  styleUrl: './registro-reserva.css',
  templateUrl: './registro-reserva.html',
})
export class RegistroReserva {
  id_concierto: number = -1;
  reserva: Reserva = new Reserva();
  concierto = signal<Concierto | null>(null);
  enviando = signal(false);
  mensaje = signal('');
  error = signal('');
  // Las mismas reglas que validar_reserva en Flask
  patrones = {
    nombre: "[a-zA-Z\\sáéíóúñüÁÉÍÓÚÑÜ\\-']{2,50}",
    apellidos: "[a-zA-Z\\sáéíóúñüÁÉÍÓÚÑÜ\\-']{2,80}",
    email: '[\\w.\\-]+@[\\w\\-]+(\\.[\\w\\-]+)+',
    telefono: '\\d{9}',
    ciudad: "[a-zA-Z\\sáéíóúñüÁÉÍÓÚÑÜ\\-']{2,50}",
    codigo_postal: '\\d{5}',
  };

  servicioConciertos: ServicioConciertos = inject(ServicioConciertos);
  activatedRoute: ActivatedRoute = inject(ActivatedRoute);
  router: Router = inject(Router);

  ngOnInit() {
    this.id_concierto = Number(this.activatedRoute.snapshot.paramMap.get('id'));
    this.servicioConciertos
      .obtenerConciertos()
      .subscribe((res) => this.concierto.set(res.find((c) => c.id === this.id_concierto) ?? null));
  }

  formatearFecha(c: Concierto): string {
    return Concierto.momento(c).toLocaleString('es-ES', { dateStyle: 'long', timeStyle: 'short' });
  }

  cambiarEntradas(paso: number) {
    this.reserva.numero_entradas = Math.min(10, Math.max(1, this.reserva.numero_entradas + paso));
  }

  formatearPrecio(importe: number): string {
    return importe.toLocaleString('es-ES', { style: 'currency', currency: 'EUR' });
  }

  registrarReserva() {
    if (this.enviando()) return;
    this.enviando.set(true);
    this.error.set('');
    this.servicioConciertos.registrarReserva(this.reserva, this.id_concierto).subscribe({
      next: (res) => this.respuestaRegistroReserva(res),
      error: (err) => this.errorRegistroReserva(err),
    });
  }

  respuestaRegistroReserva(res: string) {
    // enviando se queda a true: la reserva ya está hecha y no debe repetirse
    this.mensaje.set(res);
  }

  errorRegistroReserva(err: HttpErrorResponse) {
    this.enviando.set(false);
    // Flask devuelve el motivo como texto en los 400 y 404
    this.error.set(
      typeof err.error === 'string'
        ? err.error
        : 'No se ha podido enviar la reserva. Comprueba tu conexión e inténtalo otra vez.',
    );
  }

  volver() {
    this.router.navigate(['conciertos']);
  }
}
