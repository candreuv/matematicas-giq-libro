from manim import *
import numpy as np
config.background_color = WHITE
AZUL = "#1f5fa8"; VERDE = "#1e8449"; GRIS = "#555555"; ROJO = "#c0392b"
f = lambda x: x ** 3 - 3 * x
df = lambda x: 3 * x ** 2 - 3
A, B = -2.2, 2.2
class Derivada(Scene):
    def construct(self):
        Tex.set_default(color=BLACK); MathTex.set_default(color=BLACK)
        cfg = {"color": GRIS, "include_tip": False, "font_size": 20}
        e1 = Axes(x_range=[-2.4, 2.4, 1], y_range=[-5, 5, 2], x_length=7.4, y_length=3.1, axis_config=cfg,
                  y_axis_config={"numbers_to_include": [-4, -2, 2, 4]}).to_corner(UL, buff=0.35).shift(RIGHT * 0.2)
        e2 = Axes(x_range=[-2.4, 2.4, 1], y_range=[-4, 12, 4], x_length=7.4, y_length=3.1, axis_config=cfg,
                  x_axis_config={"numbers_to_include": [-2, -1, 1, 2]}, y_axis_config={"numbers_to_include": [-4, 4, 8, 12]}).next_to(e1, DOWN, buff=0.45)
        for e in (e1, e2):
            for ax_ in (e.get_x_axis(), e.get_y_axis()):
                for l in getattr(ax_, "numbers", []): l.set_color(GRIS)
        l1 = MathTex(r"f(x)=x^3-3x", font_size=30, color=AZUL).next_to(e1.c2p(-2.4, 5), RIGHT, buff=0.1).shift(DOWN * 0.15)
        l2 = MathTex(r"f'(x)=3x^2-3", font_size=30, color=ROJO).move_to(e2.c2p(0.9, 10.5))
        lx = MathTex("x", font_size=26, color=GRIS).next_to(e2.c2p(2.4, 0), DOWN, buff=0.15)
        g1 = e1.plot(f, x_range=[A, B], color=AZUL, stroke_width=4)
        self.add(e1, e2, l1, l2, lx); self.play(Create(g1), run_time=1.2)
        t = ValueTracker(A)
        def tang():
            tt = t.get_value(); p = e1.c2p(tt, f(tt)); q = e1.c2p(tt + 1, f(tt) + df(tt))
            d = (q - p) / np.linalg.norm(q - p)
            return Line(p - 0.85 * d, p + 0.85 * d, color=VERDE, stroke_width=4)
        T = always_redraw(tang)
        P = always_redraw(lambda: Dot(e1.c2p(t.get_value(), f(t.get_value())), color=BLACK, radius=0.07).set_z_index(5))
        D = always_redraw(lambda: Dot(e2.c2p(t.get_value(), df(t.get_value())), color=ROJO, radius=0.07).set_z_index(5))
        V = always_redraw(lambda: DashedLine(e1.c2p(t.get_value(), f(t.get_value())), e2.c2p(t.get_value(), df(t.get_value())), color=GRIS, stroke_width=1.5, dash_length=0.08))
        g2 = always_redraw(lambda: e2.plot(df, x_range=[A, max(t.get_value(), A + 0.002)], color=ROJO, stroke_width=4))
        def panel():
            tt = t.get_value(); m = df(tt)
            if abs(m) < 0.12: est, c = r"tangente horizontal: $f'=0$", BLACK
            elif m > 0: est, c = r"$f$ crece: $f'>0$", VERDE
            else: est, c = r"$f$ decrece: $f'<0$", ROJO
            return VGroup(MathTex(r"x = %.2f" % tt, font_size=32),
                          Tex(r"pendiente de la tangente:", font_size=26, color=VERDE),
                          MathTex(r"f'(x) = %.2f" % m, font_size=34, color=ROJO),
                          Tex(est, font_size=26, color=c)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.45).shift(UP * 1.2)
        info = always_redraw(panel)
        nota = VGroup(Tex(r"La pendiente de cada recta", font_size=26),
                      Tex(r"tangente es la altura de la", font_size=26),
                      Tex(r"gráfica de $f'$ en ese punto.", font_size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(RIGHT, buff=0.45).shift(DOWN * 1.8)
        self.add(g2, V, T, P, D, info); self.play(FadeIn(nota), run_time=0.5)
        self.play(t.animate.set_value(-1), run_time=3, rate_func=linear); self.wait(1)
        self.play(t.animate.set_value(1), run_time=4, rate_func=linear); self.wait(1)
        self.play(t.animate.set_value(B), run_time=3, rate_func=linear)
        self.wait(2.5)
