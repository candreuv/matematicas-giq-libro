from manim import *
import numpy as np
config.background_color = WHITE
AZUL = "#1f5fa8"; NARANJA = "#d35400"; MORADO = "#7d3c98"; VERDE = "#1e8449"; GRIS = "#555555"
s = lambda t: 60 * t - 30 * t ** 2 + 5 * t ** 3   # posicion en km, t en h
ds = lambda t: 60 - 60 * t + 15 * t ** 2
T0 = 0.5

class Secante(Scene):
    def construct(self):
        Tex.set_default(color=BLACK); MathTex.set_default(color=BLACK)
        ejes = Axes(x_range=[0, 3.3, 0.5], y_range=[0, 60, 20], x_length=6.2, y_length=5.4,
                    axis_config={"color": GRIS, "include_tip": False, "font_size": 22},
                    x_axis_config={"numbers_to_include": [1, 2, 3]}, y_axis_config={"numbers_to_include": [20, 40, 60]}).to_edge(LEFT, buff=0.5).shift(DOWN * 0.2)
        for l in ejes.get_x_axis().numbers + ejes.get_y_axis().numbers: l.set_color(GRIS)
        lx = Tex(r"$t$ (h)", font_size=26).next_to(ejes.c2p(3.3, 0), DOWN, buff=0.2)
        ly = Tex(r"$s$ (km)", font_size=26).next_to(ejes.c2p(0, 60), UP, buff=0.1)
        graf = ejes.plot(s, x_range=[0, 3.2], color=AZUL, stroke_width=4)
        tit = Tex(r"Posición de un coche: $s(t)$", font_size=32).to_corner(UR, buff=0.35)
        self.add(ejes, lx, ly); self.play(Create(graf), FadeIn(tit), run_time=1.2)
        P = Dot(ejes.c2p(T0, s(T0)), color=BLACK, radius=0.08).set_z_index(5)
        eP = MathTex("P", font_size=30).next_to(P, UP, buff=0.15).shift(LEFT*0.1)
        self.play(FadeIn(P), FadeIn(eP), run_time=0.4)
        hd = ValueTracker(2.5); hi = ValueTracker(-0.5)
        m = lambda hh: (s(T0 + hh) - s(T0)) / hh
        def recta(tr, col):
            def f():
                mm = m(tr.get_value()); x0 = max(0.0, T0 - s(T0)/mm); x1 = min(1.9, T0 + (62 - s(T0))/mm)
                return Line(ejes.c2p(x0, s(T0) + mm * (x0 - T0)), ejes.c2p(x1, s(T0) + mm * (x1 - T0)), color=col, stroke_width=3)
            return always_redraw(f)
        def punto(tr, col):
            return always_redraw(lambda: Dot(ejes.c2p(T0 + tr.get_value(), s(T0 + tr.get_value())), color=col, radius=0.08).set_z_index(5))
        X = 0.95
        def bloque(tr, col, txt, signo):
            return always_redraw(lambda: VGroup(
                Tex(txt, font_size=26, color=col),
                MathTex(r"h = %+.3f" % tr.get_value(), font_size=28),
                MathTex(r"\frac{s(0.5+h)-s(0.5)}{h} = %.2f" % m(tr.get_value()), font_size=28, color=col)
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.12))
        bd = bloque(hd, NARANJA, r"Por la derecha ($h>0$):", 1)
        bi = bloque(hi, MORADO, r"Por la izquierda ($h<0$):", -1)
        info = always_redraw(lambda: VGroup(bd.copy(), bi.copy()).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([X, 1.25, 0], aligned_edge=LEFT))
        clip = ejes.get_x_axis()  # para que las rectas no tapen el texto: se limitan en x1
        self.add(recta(hd, NARANJA), recta(hi, MORADO), punto(hd, NARANJA), punto(hi, MORADO), info)
        # se acercan por pasos y en cada paso queda trazada una copia tenue de cada secante
        def fija(tr, col):
            mm = m(tr.get_value()); x0 = max(0.0, T0 - s(T0)/mm); x1 = min(1.9, T0 + (62 - s(T0))/mm)
            return Line(ejes.c2p(x0, s(T0) + mm * (x0 - T0)), ejes.c2p(x1, s(T0) + mm * (x1 - T0)), color=col, stroke_width=2, stroke_opacity=0.35)
        HD = np.geomspace(2.5, 0.002, 12)[1:]; HI = -np.geomspace(0.5, 0.002, 12)[1:]
        self.add(fija(hd, NARANJA), fija(hi, MORADO))
        for a, b in zip(HD, HI):
            self.play(hd.animate.set_value(a), hi.animate.set_value(b), run_time=0.75, rate_func=linear)
            self.add(fija(hd, NARANJA), fija(hi, MORADO))
        m0 = ds(T0)
        x1t = T0 + (62 - s(T0))/m0
        tan = Line(ejes.c2p(0, s(T0) - m0 * T0), ejes.c2p(x1t, 62), color=VERDE, stroke_width=4)
        res = VGroup(MathTex(r"s'_-(0.5) = s'_+(0.5) = %.2f\ \text{km/h}" % m0, font_size=30, color=VERDE),
                     Tex(r"Las dos secantes tienden a la misma recta:", font_size=26),
                     Tex(r"la tangente en $P$. Existe $s'(0.5)$.", font_size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([X, -1.75, 0], aligned_edge=LEFT)
        self.play(Create(tan), FadeIn(res), run_time=1.2)
        self.wait(3.5)
