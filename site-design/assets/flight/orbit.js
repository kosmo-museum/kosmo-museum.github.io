/* Баллистика «Востока-1» для сцены полёта. Время t — секунды от старта (09:07:00 МСК, 12.04.1961).
   Наклонение 64,95°, период 89,1 мин; опорные точки: Байконур, вывод 09:18, торможение 10:25:48, посадка под Энгельсом. */
const R = Math.PI / 180, INC = 64.95 * R, WE = 360 / 86164, RATE = 360 / (89.1 * 60);
export const T = { sep1: 119, sep2: 300, orbit: 688, sunset: 1800, sunrise: 3780, retro: 4728, split: 5340, eject: 6240, land: 6480 };
const U0 = 52.47, U1 = 70.5, UE = 360 + 59.4;
export function argLat(t) {
  if (t <= 0) return U0;
  if (t < T.orbit) { const k = t / T.orbit; return U0 + (U1 - U0) * (k * k * (1.35 - .35 * k)); }
  const u = U1 + (t - T.orbit) * RATE, soft = UE - 6;
  return u < soft ? u : UE - 6 * Math.exp(-(u - soft) / 6);
}
const lonIn = (u) => Math.atan2(Math.cos(INC) * Math.sin(u * R), Math.cos(u * R)) / R;
export function ground(t) {
  const u = argLat(t), lat = Math.asin(Math.sin(INC) * Math.sin(u * R)) / R;
  const drift = WE * Math.max(0, t) * .93; // подгонка конечной точки к месту посадки
  let lon = 63.34 + lonIn(u) - lonIn(U0) - drift;
  lon = ((lon + 540) % 360) - 180;
  return { lat, lon };
}
/* подсолнечная точка 12 апреля 1961: склонение +8,5° */
export function sunPoint(t) { const utc = 6 + 7 / 60 + t / 3600; return { lat: 8.55, lon: ((-(utc - 12.01) * 15 + 540) % 360) - 180 }; }
export function vec(lat, lon) { const c = Math.cos(lat * R); return [c * Math.cos(lon * R), Math.sin(lat * R), -c * Math.sin(lon * R)]; }
export function sunElev(lat, lon, t) { const a = vec(lat, lon), s = sunPoint(t), b = vec(s.lat, s.lon); return Math.asin(a[0] * b[0] + a[1] * b[1] + a[2] * b[2]) / R; }
/* что под кораблём — по расчётной точке трассы */
export function place(t) {
  if (t < 100) return 'Байконур';
  if (t > 5760) return 'Саратовская область';
  const { lat, lon } = ground(t);
  if (t < 2000) return lon > 60 && lon < 140 ? 'Сибирь' : lon >= 140 && lat > 50 ? 'Дальний Восток' : 'Тихий океан, север';
  if (lat < 0 && t < 3300 && lon < -85) return 'Тихий океан, юг';
  if (t < 2700) return 'Тихий океан, север';
  if (lat < -48) return lon < -40 ? 'Южнее мыса Горн' : 'Южная Атлантика';
  if (lat < -17) return 'Южная Атлантика';
  if (lat < -8) return 'Берег Анголы';
  if (lat < 22) return 'Африка';
  if (lat < 31.5) return 'Египет';
  if (lat < 41) return 'Турция';
  return 'Чёрное море';
}
