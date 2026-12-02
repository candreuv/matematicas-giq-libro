from manim import *
import numpy as np
from math import factorial, exp
config.background_color = WHITE
AZUL = "#1f5fa8"; NARANJA = "#d35400"; ROJO = "#c0392b"; GRIS = "#555555"; VERDE = "#1e8449"
def P(n): return lambda x: sum(x ** k / factorial(k) for k in range(n + 1))
R = lambda n, x: abs(exp(x) - P(n)(x))
cota = lambda n, x: exp(max(x, 0)) * abs(x) ** (n + 1) / factorial(n + 1)
X0 = 2.0
class Lagrange(Scene):
    def construct(self):
        Tex.set_default(color=BLACK); MathTex.set_default(color=BLACK)
        ej = Axes(x_range=[-1, 2.6, 0.5], y_range=[0, 14, 2], x_length=6.6, y_length=5.6,
                  axis_config={"color": GRIS, "include_tip": False, "font_size": 20},
                  x_axis_config={"numbers_to_include": [-1, 1, 2]}, y_axis_config={"numbers_to_include": [2, 6, 10, 14]}).to_corner(DL, buff=0.45)
        for a_ in (ej.get_x_axis(), ej.get_y_axis()):
            for l in a_.numbers: l.set_color(GRIS)
        fg = ej.plot(np.exp, x_range=[-1, 2.6], color=AZUL, stroke_width=4)
        tit = MathTex(r"f(x)=e^x,\quad R_n(x)=f(x)-P_n(x)=\frac{e^{z}}{(n+1)!}\,x^{n+1}", font_size=32).to_edge(UP, buff=0.25)
        self.add(ej); self.play(Create(fg), FadeIn(tit), run_time=1.2)
        def poli(n):
            p = P(n); xs = np.linspace(-1, 2.6, 400); ok = [x for x in xs if p(x) <= 14]
            return ej.plot(p, x_range=[-1, max(ok)], color=NARANJA, stroke_width=4)
        # ---------- Parte 1: n = 2 fijo, x se aleja del centro
        n = 2; pg = poli(n)
        lp = MathTex(r"P_2(x)=1+x+\frac{x^2}{2}", font_size=30, color=NARANJA).move_to(ej.c2p(0.95, 12.6))
        self.play(Create(pg), FadeIn(lp), run_time=1)
        x = ValueTracker(0.0)
        seg = always_redraw(lambda: Line(ej.c2p(x.get_value(), P(n)(x.get_value())), ej.c2p(x.get_value(), exp(x.get_value())), color=ROJO, stroke_width=7))
        dot = always_redraw(lambda: Dot(ej.c2p(x.get_value(), 0), color=ROJO, radius=0.07))
        PX = 1.25
        cab = Tex(r"1) $n=2$ fijo; nos alejamos del centro $a=0$", font_size=28).move_to([PX, 2.6, 0], aligned_edge=LEFT)
        def panel1():
            xx = x.get_value()
            return VGroup(MathTex(r"x=%.2f" % xx, font_size=30),
                          MathTex(r"|R_2(x)|=|e^x-P_2(x)|=%.3f" % R(2, xx), font_size=30, color=ROJO),
                          MathTex(r"\text{cota de Lagrange: }\frac{e^{x}\,x^3}{3!}=%.3f" % cota(2, xx), font_size=28, color=GRIS)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([PX, 1.45, 0], aligned_edge=LEFT)
        info1 = always_redraw(panel1)
        mini = Axes(x_range=[0, 2.5, 0.5], y_range=[0, 6, 2], x_length=4.6, y_length=2.4,
                    axis_config={"color": GRIS, "include_tip": False, "font_size": 18},
                    x_axis_config={"numbers_to_include": [1, 2]}, y_axis_config={"numbers_to_include": [2, 4, 6]}).move_to([PX + 2.6, -1.9, 0])
        for a_ in (mini.get_x_axis(), mini.get_y_axis()):
            for l in a_.numbers: l.set_color(GRIS)
        ml = MathTex(r"|R_2(x)|", font_size=26, color=ROJO).next_to(mini.c2p(0, 6), RIGHT, buff=0.15)
        mx = MathTex("x", font_size=24, color=GRIS).next_to(mini.c2p(2.5, 0), DOWN, buff=0.1)
        traza = always_redraw(lambda: mini.plot(lambda t: R(2, t), x_range=[0, max(x.get_value(), 0.01)], color=ROJO, stroke_width=3.5))
        self.play(FadeIn(cab), FadeIn(mini), FadeIn(ml), FadeIn(mx), run_time=0.6)
        self.add(seg, dot, info1, traza)
        self.play(x.animate.set_value(2.5), run_time=6, rate_func=linear)
        msg1 = Tex(r"Cuanto más lejos del centro, mayor es el error.", font_size=26, color=ROJO).move_to([PX, 0.35, 0], aligned_edge=LEFT)
        self.play(FadeIn(msg1)); self.wait(1.5)
        self.play(x.animate.set_value(X0), run_time=1)
        self.remove(info1, traza); self.play(FadeOut(VGroup(cab, msg1, mini, ml, mx)), run_time=0.5)
        # ---------- Parte 2: x = 2 fijo, n aumenta
        cab2 = Tex(r"2) $x=2$ fijo; aumentamos el grado $n$", font_size=28).move_to([PX, 2.6, 0], aligned_edge=LEFT)
        vl = DashedLine(ej.c2p(X0, 0), ej.c2p(X0, 14), color=GRIS, stroke_width=1.5)
        barras = Axes(x_range=[0, 9, 1], y_range=[0, 5, 1], x_length=4.8, y_length=2.6,
                      axis_config={"color": GRIS, "include_tip": False, "font_size": 18},
                      x_axis_config={"numbers_to_include": range(1, 9)}, y_axis_config={"numbers_to_include": [1, 2, 3, 4, 5]}).move_to([PX + 2.7, -1.8, 0])
        for a_ in (barras.get_x_axis(), barras.get_y_axis()):
            for l in a_.numbers: l.set_color(GRIS)
        bl = MathTex(r"|R_n(2)|", font_size=26, color=ROJO).next_to(barras.c2p(0, 5), RIGHT, buff=0.15)
        bx = MathTex("n", font_size=24, color=GRIS).next_to(barras.c2p(9, 0), DOWN, buff=0.1)
        self.remove(seg, dot)
        self.play(FadeIn(cab2), Create(vl), FadeIn(barras), FadeIn(bl), FadeIn(bx), run_time=0.8)
        lab = lp; cur = pg; info = None; segm = None
        for k in range(1, 9):
            newp = poli(k)
            nlab = MathTex(r"P_{%d}(x)" % k, font_size=30, color=NARANJA).move_to(ej.c2p(0.95, 12.6))
            s_new = Line(ej.c2p(X0, P(k)(X0)), ej.c2p(X0, exp(X0)), color=ROJO, stroke_width=7)
            inf = VGroup(MathTex(r"n=%d" % k, font_size=30),
                         MathTex(r"|R_{%d}(2)|=%.4f" % (k, R(k, X0)), font_size=30, color=ROJO),
                         MathTex(r"\text{cota: }\frac{e^{2}\,2^{%d}}{%d!}=%.4f" % (k + 1, k + 1, cota(k, X0)), font_size=28, color=GRIS)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([PX, 1.45, 0], aligned_edge=LEFT)
            h = R(k, X0)
            bar = Rectangle(width=0.32, height=max(barras.c2p(0, h)[1] - barras.c2p(0, 0)[1], 0.01), fill_color=ROJO, fill_opacity=0.8, stroke_width=0).move_to(barras.c2p(k, 0), aligned_edge=DOWN)
            anims = [ReplacementTransform(cur, newp), ReplacementTransform(lab, nlab), FadeIn(bar)]
            anims += [ReplacementTransform(segm, s_new)] if segm else [FadeIn(s_new)]
            anims += [ReplacementTransform(info, inf)] if info else [FadeIn(inf)]
            self.play(*anims, run_time=0.9)
            cur, lab, segm, info = newp, nlab, s_new, inf
            self.wait(0.6)
        msg2 = VGroup(Tex(r"El error en $x=2$ tiende a 0:", font_size=26, color=VERDE),
                      MathTex(r"\frac{e^2\,2^{n+1}}{(n+1)!}\xrightarrow[n\to\infty]{}0", font_size=28, color=VERDE)).arrange(RIGHT, buff=0.2).move_to([PX, 0.3, 0], aligned_edge=LEFT)
        self.play(FadeIn(msg2)); self.wait(3)
