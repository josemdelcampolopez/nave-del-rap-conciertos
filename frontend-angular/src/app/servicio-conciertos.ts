import { inject, isDevMode, Service } from '@angular/core';
import { Observable } from 'rxjs';
import { Concierto } from './model/concierto';
import { HttpClient } from '@angular/common/http';
import { Reserva } from './model/reserva';

@Service()
export class ServicioConciertos {
  servidor_pythonanywhere: string = '/';
  servidor_local = '/server/';

  // En desarrollo se usa el proxy; en producción Flask sirve la app desde la raíz
  servidor: String = isDevMode() ? this.servidor_local : this.servidor_pythonanywhere;
  http: HttpClient = inject(HttpClient); // Lo mismo que pedirlo en el constructor

  obtenerConciertos(): Observable<Concierto[]> {
    return this.http.get<Concierto[]>(this.servidor + 'rest/obtener-conciertos');
  }

  registrarReserva(reserva: Reserva, id_concierto: number): Observable<string> {
    return this.http.post<string>(this.servidor + 'rest/registrar-reserva-concierto', {
      id_concierto: id_concierto,
      reserva: reserva,
    });
  }
}
