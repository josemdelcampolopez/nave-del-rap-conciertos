export class Concierto {
  id: number = -1;
  artista?: string;
  subgenero?: string;
  recinto?: string;
  ciudad?: string;
  fecha?: string;
  tipo_evento?: string;
  precio_entrada?: number;
  estado?: string;
  notas?: string;

  // Estáticos porque los conciertos llegan del servidor como objetos planos
  static momento(c: Concierto): Date {
    // El servidor manda "2026-12-29 17:26"
    return new Date((c.fecha ?? '').replace(' ', 'T'));
  }

  static haPasado(c: Concierto, ahora: Date = new Date()): boolean {
    return Concierto.momento(c) < ahora;
  }

  static reservable(c: Concierto, ahora: Date = new Date()): boolean {
    return c.estado === 'Programado' && !Concierto.haPasado(c, ahora);
  }
}
