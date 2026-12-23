"""Pre-simulated sprite sequences (RGBA png frames) -> renders3/seq/<name>/0001.png ...   python3 v3/seq.py"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import os
import sys

import cv2
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = R + f"/{REN}/seq/"


def fount(name="fount", n=150, v=5.2, w=3.6, h=2.1, px=210, rate=560, seed=1):
    """water jet from a broken pipe, seen from the front; origin = bottom centre + 0.35 m"""
    os.makedirs(O + name, exist_ok=True)
    r = np.random.default_rng(seed)
    W, H = int(w * px), int(h * px)
    P = np.zeros((0, 8))      # x, y(depth), z, vx, vy, vz, size, kind
    sub = 4
    dt = 1 / 24 / sub
    for f in range(n):
        for _ in range(sub):
            m = rate // sub
            a = r.uniform(0, 6.283, m)
            k = np.abs(r.normal(0, 0.42, m))
            pul = 1 + 0.06 * np.sin(f * 0.9) + 0.04 * np.sin(f * 2.3)
            vz = v * pul * r.uniform(0.80, 1.03, m) * (1 - 0.10 * k)
            q = np.stack([r.normal(0, 0.018, m), r.normal(0, 0.018, m), np.zeros(m), k * np.cos(a) * 1.15, k * np.sin(a) * 1.15, vz, r.uniform(0.6, 2.6, m), np.zeros(m)], 1)
            P = np.concatenate([P, q])
            P[:, :3] += P[:, 3:6] * dt
            P[:, 5] -= 9.8 * dt
            P[:, 3:5] *= 0.997
            hit = (P[:, 2] < 0) & (P[:, 5] < 0)
            H_ = P[hit]
            P = P[~hit]
            H_ = H_[H_[:, 7] == 0]
            if len(H_):
                H_ = H_[r.random(len(H_)) < 0.55]
                m = len(H_)
                a = r.uniform(0, 6.283, m)
                s = np.stack([H_[:, 0], H_[:, 1], np.full(m, 0.005), H_[:, 3] * 0.4 + 0.7 * np.cos(a) * r.random(m), H_[:, 4] * 0.4 + 0.7 * np.sin(a) * r.random(m), r.uniform(0.5, 1.9, m), r.uniform(0.4, 1.4, m), np.ones(m)], 1)
                P = np.concatenate([P, s])
        L = np.zeros((H, W), np.float32)
        x, z = P[:, 0], P[:, 2] - P[:, 1] * 0.30
        sh = 1 / 55
        x0, z0 = x - P[:, 3] * sh, z - (P[:, 5] - P[:, 4] * 0.30) * sh
        X = np.stack([W / 2 + x * px, H - (z + 0.35) * px, W / 2 + x0 * px, H - (z0 + 0.35) * px], 1)
        Z = np.zeros((H, W), np.uint8)
        acc = np.zeros((H, W), np.float32)
        for th in (1, 2, 3):
            sel = np.ceil(P[:, 6]).astype(int) == th
            for part in range(3):
                Z[:] = 0
                for a0, b0, c0, d0 in (X[sel][part::3] * 8).astype(int):
                    cv2.line(Z, (a0, b0), (c0, d0), 255, th, cv2.LINE_AA, 3)
                acc += Z.astype(np.float32) / 255 * (0.42 + 0.14 * th)
        dens = 1 - np.exp(-acc * 0.30)
        fine = 1 - np.exp(-acc * 0.62)
        mist = cv2.GaussianBlur(acc, (0, 0), 7) * 0.42 + cv2.GaussianBlur(acc, (0, 0), 22) * 0.30
        al = np.clip(fine * 0.92 + (1 - np.exp(-mist)) * 0.55, 0, 1)
        sg = np.clip(acc - cv2.GaussianBlur(acc, (0, 0), 5), -2, 2)
        lum = np.clip(0.50 + 0.22 * dens + 0.16 * sg, 0.30, 1)
        yy = np.linspace(0, 1, H)[:, None]
        al *= np.clip((1 - np.abs(np.linspace(-1, 1, W))[None]) / 0.06, 0, 1) * np.clip(yy / 0.03, 0, 1) * np.clip((1 - yy) / 0.14, 0, 1)
        im = np.dstack([np.clip(lum * 1.03, 0, 1), lum * 0.985, lum * 0.93, al])
        cv2.imwrite(f"{O}{name}/{f + 1:04d}.png", (np.clip(im, 0, 1) * 255).astype(np.uint8))
    print(name, n, W, H)


if __name__ == "__main__":
    for a in sys.argv[1:] or ["fount"]:
        globals()[a]()
