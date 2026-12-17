import { Concierto } from './concierto';

describe('Concierto', () => {
  const ahora = new Date(2026, 11, 16, 12, 0);
  const crear = (fecha: string, estado: string) => ({ id: 1, fecha, estado });

  it('solo se puede reservar si es futuro y está programado', () => {
    expect(Concierto.reservable(crear('2026-12-29 17:26', 'Programado'), ahora)).toBe(true);
    expect(Concierto.reservable(crear('2026-12-12 20:00', 'Programado'), ahora)).toBe(false);
    expect(Concierto.reservable(crear('2026-12-29 17:26', 'Agotado'), ahora)).toBe(false);
    expect(Concierto.reservable(crear('2026-12-29 17:26', 'Cancelado'), ahora)).toBe(false);
  });
});
