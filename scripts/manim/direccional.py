from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; GR="#555555"; RO="#c0392b"; MO="#7d3c98"
f=lambda x,y: 9-x*x-y*y
X0,Y0=1.0,1.0; Z0=f(X0,Y0)
D=lambda th: -2*X0*np.cos(th)-2*Y0*np.sin(th)
class Direccional(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-3,3,1],y_range=[-3,3,1],z_range=[0,9.5,3],x_length=5.6,y_length=5.6,z_length=4.2,
                      axis_config={"color":GR,"stroke_width":1.2,"include_ticks":False},tips=False)
        self.set_camera_orientation(phi=66*DEGREES,theta=-35*DEGREES,zoom=0.84)
        ax.shift(DOWN*0.95+LEFT*0.9)
        surf=Surface(lambda r,t: ax.c2p(r*np.cos(t),r*np.sin(t),f(r*np.cos(t),r*np.sin(t))),u_range=[0,3],v_range=[0,TAU],resolution=(14,40),
                     fill_opacity=0.55,stroke_color=WHITE,stroke_width=0.3,checkerboard_colors=False)
        surf.set_fill_by_value(axes=ax,colorscale=[("#2f6fb0",0),("#8fbbe8",9)],axis=2)
        xl=MathTex("x",font_size=30,color=GR).move_to(ax.c2p(3.4,0,0)); yl=MathTex("y",font_size=30,color=GR).move_to(ax.c2p(0,3.4,0)); zl=MathTex("z",font_size=30,color=GR).move_to(ax.c2p(0,0,10.2))
        self.add(ax); self.add_fixed_orientation_mobjects(xl,yl,zl)
        tit=VGroup(MathTex(r"f(x,y)=9-x^2-y^2",font_size=32,color=AZ),MathTex(r"P=(1,1),\ f(P)=7",font_size=30)).arrange(DOWN,aligned_edge=LEFT,buff=0.1).to_corner(UL,buff=0.3)
        self.add_fixed_in_frame_mobjects(tit)
        self.play(FadeIn(surf),run_time=1.2)
        P=Dot3D(ax.c2p(X0,Y0,Z0),color=BLACK,radius=0.08); Pb=Dot3D(ax.c2p(X0,Y0,0),color=BLACK,radius=0.06)
        Pl=DashedLine(ax.c2p(X0,Y0,0),ax.c2p(X0,Y0,Z0),color=GR,stroke_width=1.5)
        self.play(FadeIn(P),FadeIn(Pb),Create(Pl),run_time=0.6)
        th=ValueTracker(0.0); L=1.8
        def uvec():
            t=th.get_value(); return Arrow3D(ax.c2p(X0,Y0,0),ax.c2p(X0+1.2*np.cos(t),Y0+1.2*np.sin(t),0),color=MO,thickness=0.02,height=0.2,base_radius=0.07)
        def plano():
            t=th.get_value(); c,s=np.cos(t),np.sin(t)
            pts=[ax.c2p(X0-L*c,Y0-L*s,0),ax.c2p(X0+L*c,Y0+L*s,0),ax.c2p(X0+L*c,Y0+L*s,9.5),ax.c2p(X0-L*c,Y0-L*s,9.5)]
            return Polygon(*pts,fill_color=MO,fill_opacity=0.12,stroke_color=MO,stroke_width=1)
        def corte():
            t=th.get_value(); c,s=np.cos(t),np.sin(t)
            return ParametricFunction(lambda h: ax.c2p(X0+h*c,Y0+h*s,f(X0+h*c,Y0+h*s)),t_range=[-L,L],color=MO,stroke_width=4)
        def tang():
            t=th.get_value(); c,s=np.cos(t),np.sin(t); d=D(t); a=1.0
            return Line(ax.c2p(X0-a*c,Y0-a*s,Z0-a*d),ax.c2p(X0+a*c,Y0+a*s,Z0+a*d),color=NA,stroke_width=5)
        U=always_redraw(uvec); PL=always_redraw(plano); C=always_redraw(corte); T=always_redraw(tang)
        ul=MathTex(r"\mathbf u",font_size=30,color=MO)
        def upd_ul(m):
            m.move_to(ax.c2p(X0+1.55*np.cos(th.get_value()),Y0+1.55*np.sin(th.get_value()),0))
        ul.add_updater(upd_ul); upd_ul(ul); self.add_fixed_orientation_mobjects(ul)
        self.play(FadeIn(U),FadeIn(PL),run_time=0.8)
        self.play(Create(C),run_time=0.8); self.play(Create(T),run_time=0.6)
        self.add(U,PL,C,T)
        def panel():
            t=th.get_value(); d=D(t)
            return VGroup(MathTex(r"\mathbf u=(\cos\theta,\ \sin\theta),\ \theta=%d^\circ"%round(np.degrees(t)%360),font_size=28,color=MO),
                          MathTex(r"D_{\mathbf u}f(P)=-2\cos\theta-2\sin\theta",font_size=28),
                          MathTex(r"=%.2f"%d,font_size=32,color=NA),
                          Tex(r"pendiente de la recta naranja",font_size=24,color=NA)).arrange(DOWN,aligned_edge=LEFT,buff=0.12).to_corner(UR,buff=0.3)
        pan=panel()
        def upd_pan(m):
            m.become(panel()); self.add_fixed_in_frame_mobjects(m)
        pan.add_updater(upd_pan); self.add_fixed_in_frame_mobjects(pan)
        nota=VGroup(Tex(r"El plano vertical por $P$ en la dirección $\mathbf u$",font_size=25),
                    Tex(r"corta la superficie en una curva (morada).",font_size=25),
                    Tex(r"$D_{\mathbf u}f(P)$ es la pendiente de su tangente.",font_size=25)).arrange(DOWN,aligned_edge=LEFT,buff=0.06).to_corner(DL,buff=0.3)
        self.add_fixed_in_frame_mobjects(nota); self.play(FadeIn(nota),run_time=0.5)
        mini=Axes(x_range=[0,360,90],y_range=[-3,3,1],x_length=3.6,y_length=2.0,axis_config={"color":GR,"stroke_width":1.5,"include_tip":False,"font_size":16},
                  x_axis_config={"numbers_to_include":[90,180,270,360]},y_axis_config={"numbers_to_include":[-2,2]}).to_corner(DR,buff=0.45)
        for a_ in (mini.get_x_axis(),mini.get_y_axis()):
            for l in a_.numbers: l.set_color(GR)
        ml=MathTex(r"D_{\mathbf u}f(P)",font_size=24,color=NA).next_to(mini.c2p(0,3),RIGHT,buff=0.1)
        mx=MathTex(r"\theta",font_size=24,color=GR).next_to(mini.c2p(360,0),RIGHT,buff=0.08)
        self.add_fixed_in_frame_mobjects(mini,ml,mx); self.play(FadeIn(mini),FadeIn(ml),FadeIn(mx),run_time=0.4)
        def traza():
            t=min(th.get_value(),TAU)
            g=VGroup(mini.plot(lambda a: D(np.radians(a)),x_range=[0,max(np.degrees(t),0.5)],color=NA,stroke_width=3))
            g.add(Dot(mini.c2p(np.degrees(th.get_value())%360,D(th.get_value())),color=NA,radius=0.05))
            return g
        tr=traza()
        def upd_tr(m):
            m.become(traza()); self.add_fixed_in_frame_mobjects(m)
        tr.add_updater(upd_tr); self.add_fixed_in_frame_mobjects(tr)
        self.wait(1)
        self.play(th.animate.set_value(TAU),run_time=14,rate_func=linear)
        fin=VGroup(Tex(r"Máxima en $\theta=225^\circ$ ($\mathbf u$ hacia la cima): $2\sqrt2\approx2.83$",font_size=25,color=VE),
                   Tex(r"Nula en $\theta=135^\circ$ y $315^\circ$; mínima en $\theta=45^\circ$",font_size=25,color=VE)).arrange(DOWN,aligned_edge=LEFT,buff=0.08)
        self.play(FadeOut(nota),run_time=0.3)
        fin.to_corner(DL,buff=0.3); self.add_fixed_in_frame_mobjects(fin)
        self.play(th.animate.set_value(TAU+5*PI/4),FadeIn(fin),run_time=3,rate_func=smooth)
        self.wait(2.5)
