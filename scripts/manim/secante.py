from manim import *
import numpy as np
config.background_color = WHITE
AZUL = "#1f5fa8"; NARANJA = "#d35400"; MORADO = "#7d3c98"; VERDE = "#1e8449"; GRIS = "#555555"
s = lambda t: 60 * t - 30 * t ** 2 + 5 * t ** 3   # posicion en km, t en h
ds = lambda t: 60 - 60 * t + 15 * t ** 2
T0 = 0.8
XMAX, YMAX = 3.2, 60

class Secante(Scene):
    def construct(self):
        Tex.set_default(color=BLACK); MathTex.set_default(color=BLACK)
        ejes = Axes(x_range=[0, 3.3, 0.5], y_range=[0, 60, 20], x_length=6.2, y_length=5.4,
                    axis_config={"color": GRIS, "include_tip": False, "font_size": 22},
                    x_axis_config={"numbers_to_include": [1, 2, 3]}, y_axis_config={"numbers_to_include": [20, 40, 60]}).to_edge(LEFT, buff=0.5).shift(DOWN * 0.2)
        for l in ejes.get_x_axis().numbers + ejes.get_y_axis().numbers: l.set_color(GRIS)
        lx = Tex(r"$t$ (h)", font_size=26).next_to(ejes.c2p(3.3, 0), DOWN, buff=0.2)
        ly = Tex(r"$s$ (km)", font_size=26).next_to(ejes.c2p(0, 60), UP, buff=0.1)
        graf = ejes.plot(s, x_range=[0, XMAX], color=AZUL, stroke_width=4)
        tit = Tex(r"Posición de un coche: $s(t)$", font_size=32).to_corner(UR, buff=0.35)
        self.add(ejes, lx, ly); self.play(Create(graf), FadeIn(tit), run_time=1.2)
        P = Dot(ejes.c2p(T0, s(T0)), color=BLACK, radius=0.08).set_z_index(6)
        eP = MathTex("P", font_size=30).next_to(P, UP, buff=0.18).shift(LEFT * 0.15).set_z_index(6)
        self.play(FadeIn(P), FadeIn(eP), run_time=0.4)
        m = lambda hh: (s(T0 + hh) - s(T0)) / hh
        def recta_por(t1, t2, col, ext=0.7):
            # recta que pasa por (t1,s(t1)) y (t2,s(t2)), prolongada un poco y recortada al recuadro de la gráfica
            mm = (s(t2) - s(t1)) / (t2 - t1); y = lambda x: s(t1) + mm * (x - t1)
            a, b = min(min(t1, t2) - 0.25, T0 - ext), max(max(t1, t2) + 0.25, T0 + ext)
            a, b = max(a, 0.0), min(b, XMAX)
            if mm > 0: a, b = max(a, t1 - s(t1) / mm), min(b, t1 + (YMAX - s(t1)) / mm)
            elif mm < 0: a, b = max(a, t1 + (YMAX - s(t1)) / mm), min(b, t1 - s(t1) / mm)
            return Line(ejes.c2p(a, y(a)), ejes.c2p(b, y(b)), color=col, stroke_width=3.5)
        u = ValueTracker(0)
        hd = lambda: max(2.4 * (1 - u.get_value()) ** 2, 0.002)
        hi = lambda: -max(0.8 * (1 - u.get_value()) ** 2, 0.002)
        secd = always_redraw(lambda: recta_por(T0, T0 + hd(), NARANJA))
        seci = always_redraw(lambda: recta_por(T0, T0 + hi(), MORADO))
        Qd = always_redraw(lambda: Dot(ejes.c2p(T0 + hd(), s(T0 + hd())), color=NARANJA, radius=0.08).set_z_index(5))
        Qi = always_redraw(lambda: Dot(ejes.c2p(T0 + hi(), s(T0 + hi())), color=MORADO, radius=0.08).set_z_index(5))
        X = 0.95
        def bloque(h, col, txt):
            return VGroup(Tex(txt, font_size=26, color=col),
                          MathTex(r"h = %+.3f" % h, font_size=28),
                          MathTex(r"\frac{s(0.8+h)-s(0.8)}{h} = %.2f" % m(h), font_size=28, color=col)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        info = always_redraw(lambda: VGroup(bloque(hd(), NARANJA, r"Por la derecha ($h>0$):"),
                                            bloque(hi(), MORADO, r"Por la izquierda ($h<0$):")).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([X, 1.25, 0], aligned_edge=LEFT))
        self.add(secd, seci, Qd, Qi, info)
        self.wait(0.5)
        self.play(u.animate.set_value(1), run_time=9, rate_func=rate_functions.ease_in_out_sine)
        m0 = ds(T0)
        tan = always_redraw(lambda: recta_por(T0 - 0.001, T0 + 0.001, VERDE, ext=0.9).set_stroke(width=4.5))
        res = VGroup(MathTex(r"s'_-(0.8) = s'_+(0.8) = %.1f\ \text{km/h}" % m0, font_size=30, color=VERDE),
                     Tex(r"Las dos secantes tienden a la misma recta:", font_size=26),
                     Tex(r"la tangente en $P$. Existe $s'(0.8)$.", font_size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([X, -1.75, 0], aligned_edge=LEFT)
        self.play(FadeIn(tan), FadeIn(res), run_time=1.2)
        self.wait(3.5)
