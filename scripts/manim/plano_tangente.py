from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; GR="#555555"; RO="#c0392b"
# Coordenadas locales: x = 1 + w u, y = 1 + w v, z = 3 + w Z  (ventana que se encoge alrededor de P)
# f en locales: Z = 4u + 2v + w (2u^2 + v^2);  plano tangente: Z = 4u + 2v
class PlanoTangente(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-1,1,0.5],y_range=[-1,1,0.5],z_range=[-7,10,7],x_length=5.0,y_length=5.0,z_length=4.6,
                      axis_config={"color":GR,"stroke_width":1.2,"include_ticks":False},tips=False)
        self.set_camera_orientation(phi=72*DEGREES,theta=-130*DEGREES,zoom=1.0)
        w=ValueTracker(1.0)
        F=lambda u,v,ww: 4*u+2*v+ww*(2*u*u+v*v)
        def surf():
            s=Surface(lambda u,v: ax.c2p(u,v,F(u,v,w.get_value())),u_range=[-1,1],v_range=[-1,1],resolution=(18,18),
                      fill_opacity=0.95,stroke_color=WHITE,stroke_width=0.35,checkerboard_colors=False)
            s.set_fill_by_value(axes=ax,colorscale=[("#173f73",-6),("#2f6fb0",0),("#8fbbe8",9)],axis=2)
            return s
        S=always_redraw(surf)
        plane=Surface(lambda u,v: ax.c2p(u,v,4*u+2*v),u_range=[-1,1],v_range=[-1,1],resolution=(10,10),fill_opacity=0.0,
                      checkerboard_colors=False,stroke_color=NA,stroke_width=2.2)
        P=Dot3D(ax.c2p(0,0,0),color=BLACK,radius=0.08)
        def gaps():
            g=VGroup()
            for u,v in [(1,1),(1,-1),(-1,1),(-1,-1),(1,0),(0,1),(-1,0),(0,-1)]:
                g.add(Line(ax.c2p(u,v,4*u+2*v),ax.c2p(u,v,F(u,v,w.get_value())),color=RO,stroke_width=5))
            return g
        G=always_redraw(gaps)
        t1=MathTex(r"z=f(x,y)=2x^2+y^2",font_size=32,color=AZ)
        t2=MathTex(r"z=L(x,y)=3+4(x-1)+2(y-1)",font_size=32,color=NA)
        t3=Tex(r"plano tangente en $P=(1,1,3)$",font_size=28,color=NA)
        cab=VGroup(t1,t2,t3).arrange(DOWN,aligned_edge=LEFT,buff=0.12).to_corner(UL,buff=0.3)
        self.add(ax); self.add_fixed_in_frame_mobjects(cab); cab.set_opacity(0)
        self.play(FadeIn(S),run_time=1.2); self.add(P)
        self.play(cab[0].animate.set_opacity(1),run_time=0.5)
        self.play(FadeIn(plane),cab[1].animate.set_opacity(1),cab[2].animate.set_opacity(1),run_time=1.2)
        self.add(G)
        self.begin_ambient_camera_rotation(rate=0.05)
        def panel():
            ww=w.get_value()
            return VGroup(MathTex(r"\text{ventana: }|x-1|,\ |y-1|\le %.3f"%ww,font_size=28),
                          MathTex(r"\text{separación máxima }|f-L| = %.4f"%(3*ww*ww),font_size=28,color=RO),
                          MathTex(r"\frac{\text{separación}}{\text{tamaño de la ventana}}\approx %.3f"%(3*ww/np.sqrt(2)),font_size=28,color=RO)
                          ).arrange(DOWN,aligned_edge=LEFT,buff=0.14).to_corner(DL,buff=0.3)
        pan=always_redraw(panel); self.add_fixed_in_frame_mobjects(pan)
        nota=VGroup(Tex(r"Cada fotograma amplía la ventana",font_size=26),Tex(r"alrededor de $P$ para que ocupe",font_size=26),Tex(r"siempre el mismo espacio.",font_size=26)).arrange(DOWN,aligned_edge=LEFT,buff=0.06).to_corner(UR,buff=0.3)
        self.add_fixed_in_frame_mobjects(nota); self.play(FadeIn(nota),run_time=0.5)
        self.wait(1.5)
        self.play(w.animate.set_value(0.02),run_time=8,rate_func=rate_functions.ease_in_out_sine)
        lim=MathTex(r"\lim_{(x,y)\to(1,1)}\frac{f(x,y)-L(x,y)}{\|(x,y)-(1,1)\|}=0",font_size=32,color=VE)
        txt=Tex(r"La superficie se confunde con su plano tangente:",font_size=26,color=VE)
        fin=VGroup(txt,lim).arrange(DOWN,aligned_edge=LEFT,buff=0.1).to_corner(UR,buff=0.3)
        self.play(FadeOut(nota),run_time=0.3)
        self.add_fixed_in_frame_mobjects(fin); self.play(FadeIn(fin),run_time=0.8)
        self.wait(3)
