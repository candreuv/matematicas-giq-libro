from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"

def T(p): x,y,z=p; return np.array([x-z, y-z, 0.0])

class Dimensiones(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-3,3,1],y_range=[-3,3,1],z_range=[-2,2,1],x_length=6,y_length=6,z_length=4,
                      axis_config={"color":GR,"stroke_width":2},tips=False)
        self.set_camera_orientation(phi=66*DEGREES,theta=-52*DEGREES,zoom=1.3)
        self.add(ax)
        s=ValueTracker(0)
        P=lambda p: ax.c2p(*p)
        def mov(p):
            tt=s.get_value(); return (1-tt)*np.array(p,dtype=float)+tt*T(p)
        ks=[-1,0,1]
        segs=[]
        for a in ks:
            for b in ks:
                segs.append(([-1,a,b],[1,a,b])); segs.append(([a,-1,b],[a,1,b])); segs.append(([a,b,-1],[a,b,1]))
        def grid():
            g=VGroup()
            for p,q in segs:
                pts=[P(mov((1-u)*np.array(p)+u*np.array(q))) for u in np.linspace(0,1,3)]
                m=VMobject(stroke_color=AZ,stroke_width=2.2,stroke_opacity=0.8); m.set_points_as_corners(pts); g.add(m)
            return g
        cube=always_redraw(grid)
        def kline():
            a=P(mov(np.array([1.7,1.7,1.7]))); b=P(mov(np.array([-1.7,-1.7,-1.7])))
            return Line(b,a,color=RO,stroke_width=7)
        ker=always_redraw(kline)
        orig=Dot3D(P([0,0,0]),color=BLACK,radius=0.07)

        tit=MathTex(r"T(x,y,z)=(x-z,\ y-z,\ 0)",font_size=34).to_corner(UL,buff=0.3)
        self.add_fixed_in_frame_mobjects(tit)
        self.play(Create(cube),run_time=1.5)
        l1=Tex(r"$\mathrm N(T)$: la recta generada por $(1,1,1)$",font_size=28,color=RO)
        l1.to_corner(DL,buff=0.35)
        self.add_fixed_in_frame_mobjects(l1)
        self.play(Create(ker),FadeIn(l1),run_time=1.2)
        self.add(orig)
        self.wait(0.6)
        self.begin_ambient_camera_rotation(rate=0.12)
        self.play(s.animate.set_value(1),run_time=4.5,rate_func=smooth)
        self.stop_ambient_camera_rotation()
        plane=Surface(lambda u,v: P([u,v,0]),u_range=[-2.6,2.6],v_range=[-2.6,2.6],resolution=(6,6),
                      fill_color=VE,fill_opacity=0.25,stroke_color=VE,stroke_width=0.5,checkerboard_colors=False)
        rd=Dot3D(P([0,0,0]),color=RO,radius=0.11)
        self.play(FadeIn(plane),FadeIn(rd),run_time=1)
        self.play(rd.animate.scale(1.8),run_time=0.4); self.play(rd.animate.scale(1/1.8),run_time=0.4)
        rows=[(r"$\dim\mathrm N(T)=1$\ \ (se pierde: va al $\mathbf 0$)",RO),
              (r"$\dim\mathrm{Im}(T)=2$\ \ (sobrevive: un plano)",VE),
              (r"$1+2=3=\dim\mathbb R^3$",BLACK)]
        g=VGroup(*[Tex(t,font_size=28,color=c) for t,c in rows]).arrange(DOWN,aligned_edge=LEFT,buff=0.16)
        box=SurroundingRectangle(g,color=GR,buff=0.2,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.92)
        pan=VGroup(box,g).to_corner(UR,buff=0.3)
        self.add_fixed_in_frame_mobjects(pan)
        self.play(FadeIn(pan),run_time=1)
        self.wait(3.5)
