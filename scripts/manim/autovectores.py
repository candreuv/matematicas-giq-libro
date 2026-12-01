from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"
A=np.array([[2.,1.],[1.,2.]])

class Autovectores(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        u=1.05; O=LEFT*2.3+DOWN*0.2
        P=lambda v: O+u*np.array([v[0],v[1],0])
        t=ValueTracker(0)
        ax=VGroup(Line(P((-3.6,0)),P((3.6,0)),color=GR,stroke_width=1.5),Line(P((0,-3.4)),P((0,3.4)),color=GR,stroke_width=1.5))
        # rectas propias
        r1=DashedLine(P((-3.3,-3.3)),P((3.3,3.3)),color=VE,stroke_width=2.5,dash_length=0.12)
        r2=DashedLine(P((-2.4,2.4)),P((2.4,-2.4)),color=RO,stroke_width=2.5,dash_length=0.12)
        self.add(ax)
        angs=np.arange(0,360,15)*DEGREES
        def col(a):
            d=np.degrees(a)%180
            if abs(d-45)<1e-6: return VE
            if abs(d-135)<1e-6: return RO
            return AZ
        def M(v): tt=t.get_value(); return (1-tt)*v+tt*(A@v)
        def arrows():
            g=VGroup()
            for a in angs:
                v=np.array([np.cos(a),np.sin(a)]); w=M(v); c=col(a); special=c!=AZ
                g.add(Arrow(P((0,0)),P(w),buff=0,color=c,stroke_width=6 if special else 3.2,
                            tip_length=0.22 if special else 0.14,max_tip_length_to_length_ratio=0.3,stroke_opacity=1 if special else 0.75))
            return g
        def curve():
            pts=[P(M(np.array([np.cos(s),np.sin(s)]))) for s in np.linspace(0,2*PI,120)]
            m=VMobject(stroke_color=NA,stroke_width=2.5); m.set_points_smoothly(pts); return m
        arr=always_redraw(arrows); cur=always_redraw(curve)
        mat=MathTex(r"A=\begin{pmatrix}2&1\\1&2\end{pmatrix}",font_size=40)
        l1=Tex(r"Casi todos los vectores giran",font_size=30,color=AZ)
        info=VGroup(mat,l1).arrange(DOWN,aligned_edge=LEFT,buff=0.3).to_corner(UR,buff=0.45)
        self.add(cur,arr,info)
        self.wait(1)
        self.play(t.animate.set_value(1),run_time=3.5,rate_func=smooth)
        self.wait(0.5)
        self.play(Create(r1),Create(r2),run_time=1)
        e1=MathTex(r"A\begin{pmatrix}1\\1\end{pmatrix}=3\begin{pmatrix}1\\1\end{pmatrix}",font_size=34,color=VE)
        e2=MathTex(r"A\begin{pmatrix}1\\-1\end{pmatrix}=1\begin{pmatrix}1\\-1\end{pmatrix}",font_size=34,color=RO)
        l2=Tex(r"\ldots salvo los autovectores:\\ no salen de su recta",font_size=30)
        g2=VGroup(l2,e1,e2).arrange(DOWN,aligned_edge=LEFT,buff=0.3).next_to(info,DOWN,aligned_edge=LEFT,buff=0.45)
        self.play(FadeIn(l2),run_time=0.7); self.play(Write(e1),run_time=0.9); self.play(Write(e2),run_time=0.9)
        self.wait(0.5)
        self.play(t.animate.set_value(0),run_time=2,rate_func=smooth)
        self.play(t.animate.set_value(1),run_time=2,rate_func=smooth)
        self.wait(2.5)
