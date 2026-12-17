import { ApplicationRef, Component, computed, inject, signal } from '@angular/core';
import { NgTemplateOutlet } from '@angular/common';
import { Router } from '@angular/router';
import { Concierto } from '../model/concierto';
import { ServicioConciertos } from '../servicio-conciertos';

@Component({
  imports: [NgTemplateOutlet],
  selector: 'app-conciertos',
  styleUrl: './conciertos.css',
  templateUrl: './conciertos.html',
})
export class Conciertos {
  conciertos = signal<Concierto[]>([]);
  conciertoSeleccionado = signal<Concierto | null>(null);
  // Posición del bloque rojo que sigue al cursor (null = oculto)
  resalte = signal<{ top: number; alto: number } | null>(null);
  servicioConciertos: ServicioConciertos = inject(ServicioConciertos);
  router: Router = inject(Router);
  appRef: ApplicationRef = inject(ApplicationRef);

  // Del más cercano al más lejano
  proximos = computed(() =>
    this.conciertos()
      .filter((c) => !Concierto.haPasado(c))
      .sort((a, b) => Concierto.momento(a).getTime() - Concierto.momento(b).getTime()),
  );

  // Del más reciente al más antiguo
  pasados = computed(() =>
    this.conciertos()
      .filter((c) => Concierto.haPasado(c))
      .sort((a, b) => Concierto.momento(b).getTime() - Concierto.momento(a).getTime()),
  );

  ngOnInit(): void {
    this.servicioConciertos
      .obtenerConciertos()
      .subscribe((res) => this.procesarRespuestaConciertos(res));
  }

  procesarRespuestaConciertos(res: Concierto[]) {
    //alert('Respuesta recibida mira la consola');
    console.log(res);
    this.conciertos.set(res);
  }

  formatearFecha(c: Concierto, opciones: Intl.DateTimeFormatOptions): string {
    return Concierto.momento(c).toLocaleString('es-ES', opciones);
  }

  reservable(c: Concierto): boolean {
    return Concierto.reservable(c);
  }

  resaltar(fila: HTMLElement) {
    this.resalte.set({ top: fila.offsetTop, alto: fila.offsetHeight });
  }

  // Abrir la entrada con los detalles del concierto pulsado, haciendo crecer la fila
  mostrarDetalles(c: Concierto, hoja: HTMLDialogElement, fila: HTMLElement) {
    this.conciertoSeleccionado.set(c);
    this.animar(fila, hoja, () => {
      // Pintar los datos antes de abrir, para que la animación mida el tamaño final
      this.appRef.tick();
      hoja.showModal();
    });
  }

  animar(origen: HTMLElement, destino: HTMLElement, cambio: () => void) {
    if (!document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) {
      cambio();
      return;
    }

    origen.style.viewTransitionName = 'entrada';
    const transicion = document.startViewTransition(() => {
      origen.style.viewTransitionName = '';
      destino.style.viewTransitionName = 'entrada';
      cambio();
    });
    transicion.finished.finally(() => (destino.style.viewTransitionName = ''));
  }

  registrarReserva(id: number) {
    this.router.navigate(['registro-reserva', id]);
  }
}
