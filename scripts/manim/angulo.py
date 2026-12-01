from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; AM="#b7950b"
U=1.0; O=np.array([-2.6,-0.4,0])
def P(v): return O+U*np.array([v[0],v[1],0])
u=np.array([3.,1.]); nu=np.linalg.norm(u); uh=u/nu; R=2.3

class Angulo(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        th=ValueTracker(20*DEGREES)
        base=np.arctan2(u[1],u[0])
        line=DashedLine(P(-1.3*u),P(1.4*u),color=GR,stroke_width=1.5)
        circ=Circle(radius=R*U,color=GR,stroke_width=1,stroke_opacity=0.4).move_to(P((0,0)))
        Ua=Arrow(P((0,0)),P(u),buff=0,color=AZ,stroke_width=7,tip_length=0.22)
        Ul=MathTex(r"\mathbf u",color=AZ,font_size=38).next_to(P(u),RIGHT,buff=0.08)
        self.add(line,circ,Ua,Ul)
        def vv(): a=base+th.get_value(); return R*np.array([np.cos(a),np.sin(a)])
        V=always_redraw(lambda: Arrow(P((0,0)),P(vv()),buff=0,color=AM,stroke_width=7,tip_length=0.22))
        Vl=always_redraw(lambda: MathTex(r"\mathbf v",color=AM,font_size=38).move_to(P(vv()*1.13)))
        def proj(): v=vv(); return (v@uh)*uh
        def pcol(): return VE if vv()@u>1e-6 else (RO if vv()@u<-1e-6 else GR)
        Pa=always_redraw(lambda: Line(P((0,0)),P(proj()),color=pcol(),stroke_width=10))
        D=always_redraw(lambda: DashedLine(P(vv()),P(proj()),color=GR,stroke_width=2))
        arc=always_redraw(lambda: Arc(radius=0.55,start_angle=base,angle=th.get_value() if th.get_value()<=PI else th.get_value()-2*PI,arc_center=P((0,0)),color=BLACK,stroke_width=2))
        self.add(Pa,D,V,Vl,arc)
        def ang(): t=th.get_value()%(2*PI); return np.degrees(t if t<=PI else 2*PI-t)
        panel_g=VGroup(
            Tex(r"Ángulo $\alpha$:",font_size=32),
            Tex(r"$\cos\alpha$:",font_size=32),
            Tex(r"$\langle\mathbf u,\mathbf v\rangle=\|\mathbf u\|\,\|\mathbf v\|\cos\alpha$:",font_size=32)).arrange(DOWN,aligned_edge=LEFT,buff=0.35)
        panel_g.to_corner(UR,buff=0.5).shift(LEFT*1.4)
        n1=always_redraw(lambda: DecimalNumber(ang(),num_decimal_places=0,unit=r"^\circ",color=BLACK,font_size=34).next_to(panel_g[0],RIGHT,buff=0.2))
        n2=always_redraw(lambda: DecimalNumber(np.cos(np.radians(ang())),num_decimal_places=2,include_sign=True,color=BLACK,font_size=34).next_to(panel_g[1],RIGHT,buff=0.2))
        n3=always_redraw(lambda: DecimalNumber(float(vv()@u),num_decimal_places=2,include_sign=True,color=pcol(),font_size=34).next_to(panel_g[2],DOWN,aligned_edge=LEFT,buff=0.15))
        box=SurroundingRectangle(VGroup(panel_g,Line(panel_g.get_left(),panel_g.get_right()).next_to(panel_g,DOWN,buff=0.6)),color=GR,buff=0.25,corner_radius=0.1,stroke_width=1.5)
        self.add(box,panel_g,n1,n2,n3)
        msg=[None]
        def say(t,c):
            m=Tex(t,font_size=30,color=c).to_edge(DOWN,buff=0.35)
            if msg[0] is None: self.play(FadeIn(m),run_time=0.4)
            else: self.play(ReplacementTransform(msg[0],m),run_time=0.4)
            msg[0]=m
        self.wait(0.8)
        say(r"La sombra verde es la proyecci\'on de $\mathbf v$ sobre la recta de $\mathbf u$",VE)
        self.play(th.animate.set_value(0),run_time=1.5); say(r"$\alpha=0^\circ$: misma direcci\'on, $\cos\alpha=1$ y el producto es m\'aximo",VE); self.wait(1.2)
        self.play(th.animate.set_value(PI/2),run_time=2.5); say(r"$\alpha=90^\circ$: ortogonales, $\langle\mathbf u,\mathbf v\rangle=0$, sin sombra",GR); self.wait(1.2)
        self.play(th.animate.set_value(PI),run_time=2.5); say(r"$\alpha=180^\circ$: sentidos opuestos, $\cos\alpha=-1$ (sombra roja)",RO); self.wait(1.2)
        self.play(th.animate.set_value(2*PI+20*DEGREES),run_time=4,rate_func=linear)
        say(r"$\cos\alpha$ mide la alineaci\'on, sin importar las longitudes",BLACK)
        self.wait(2.5)
