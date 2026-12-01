from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; AM="#b7950b"; MO="#7d3c98"
U=0.7; O=np.array([-4.2,-2.6,0])
def P(x,y): return O+U*np.array([x,y,0])
def arrow(a,b,col,w=6):
    return Arrow(P(*a),P(*b),buff=0,color=col,stroke_width=w,max_tip_length_to_length_ratio=0.12,tip_length=0.2)

class Coordenadas(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        # cuadricula canonica
        grid=VGroup()
        for k in range(-8,16):
            grid.add(Line(P(k,-6),P(k,12),stroke_color=AZ,stroke_width=1.2,stroke_opacity=0.45))
            grid.add(Line(P(-8,k),P(16,k),stroke_color=AZ,stroke_width=1.2,stroke_opacity=0.45))
        axes=VGroup(Line(P(-1,0),P(8.5,0),color=GR,stroke_width=2),Line(P(0,-1),P(0,7.5),color=GR,stroke_width=2))
        x=(4,5)
        X=arrow((0,0),x,AM,7); Xl=MathTex(r"\mathbf x",color=AM,font_size=40).next_to(P(*x),UP,buff=0.1)
        self.add(grid,axes)
        e1=arrow((0,0),(1,0),AZ); e2=arrow((0,0),(0,1),AZ)
        self.play(GrowArrow(X),FadeIn(Xl),run_time=1)
        self.play(GrowArrow(e1),GrowArrow(e2),run_time=0.8)
        # panel
        def panel(lines):
            g=VGroup(*[MathTex(t,font_size=34,color=c) if m else Tex(t,font_size=30,color=c) for t,c,m in lines]).arrange(DOWN,aligned_edge=LEFT,buff=0.2)
            b=SurroundingRectangle(g,color=GR,buff=0.25,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.95)
            return VGroup(b,g).to_corner(UR,buff=0.3)
        p1=panel([(r"Base can\'onica $\{\mathbf e_1,\mathbf e_2\}$",AZ,False),(r"\mathbf x=4\,\mathbf e_1+5\,\mathbf e_2",BLACK,True),(r"[\mathbf x]_{\mathcal C}=(4,\,5)",AZ,True)])
        self.play(FadeIn(p1),run_time=0.6)
        s1=arrow((0,0),(4,0),AZ,5); s2=arrow((4,0),(4,5),AZ,5)
        self.play(GrowArrow(s1),run_time=1); self.play(GrowArrow(s2),run_time=1)
        self.wait(1)
        # cambio a la base B
        Pm=np.array([[2,-1],[1,1]],dtype=float)
        gridB=VGroup()
        for k in range(-6,10):
            a=Pm@np.array([k,-8]); b=Pm@np.array([k,10]); gridB.add(Line(P(*a),P(*b),stroke_color=VE,stroke_width=1.2,stroke_opacity=0.5))
            a=Pm@np.array([-8,k]); b=Pm@np.array([10,k]); gridB.add(Line(P(*a),P(*b),stroke_color=VE,stroke_width=1.2,stroke_opacity=0.5))
        v1=arrow((0,0),(2,1),VE); v2=arrow((0,0),(-1,1),VE)
        L1=MathTex(r"\mathbf v_1",color=VE,font_size=34).next_to(P(2,1),DOWN,buff=0.1); L2=MathTex(r"\mathbf v_2",color=VE,font_size=34).next_to(P(-1,1),LEFT,buff=0.1)
        self.play(FadeOut(s1),FadeOut(s2),FadeOut(p1),run_time=0.6)
        self.play(ReplacementTransform(grid,gridB),ReplacementTransform(e1,v1),ReplacementTransform(e2,v2),FadeIn(L1),FadeIn(L2),run_time=2.5)
        p2=panel([(r"Base $\mathcal B=\{\mathbf v_1,\mathbf v_2\}$",VE,False),(r"\mathbf v_1=(2,1),\ \ \mathbf v_2=(-1,1)",BLACK,True),(r"\mathbf x=3\,\mathbf v_1+2\,\mathbf v_2",BLACK,True),(r"[\mathbf x]_{\mathcal B}=(3,\,2)",VE,True)])
        self.play(FadeIn(p2),run_time=0.6)
        t1=arrow((0,0),(6,3),VE,5); t2=arrow((6,3),(4,5),VE,5)
        self.play(GrowArrow(t1),run_time=1.2); self.play(GrowArrow(t2),run_time=1)
        self.play(Indicate(X,color=AM,scale_factor=1.05),run_time=1)
        msg=Tex(r"El vector no se mueve: cambian la cuadr\'icula y las coordenadas",font_size=30)
        mb=BackgroundRectangle(msg,color=WHITE,fill_opacity=0.95,buff=0.12); VGroup(mb,msg).to_edge(DOWN,buff=0.25)
        self.play(FadeIn(mb),Write(msg),run_time=1.2)
        self.wait(3.5)
