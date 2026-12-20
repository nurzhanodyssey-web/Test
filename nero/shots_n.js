import { THREE, envFor } from './kit_c.js';
import { buildRoulette, CAST } from './roulette3d.js';
export const W = 720, H = 1280, RW = 576, RH = 1024;
let REN = null; export const setRenderer = r => { REN = r };
export const SHOTS = []; const S = (t0, t1, build, ov) => SHOTS.push({ t0, t1, build, ov });
S(0, 6.3, () => buildRoulette({ cast: CAST, winner: 'nero', pool: ['stalin', 'napoleon', 'ivan', 'caligula', 'dracula'], env: envFor(REN), RW, RH, spin: 3.8 }), 'roulette');
