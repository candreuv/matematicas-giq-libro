from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; AM="#b7950b"
U=0.27; O=np.array([-6.6,-3.45,0])
def P(x,y): return O+U*np.array([x,y,0])
def arrow(a,b,col,w=6):
    return Arrow(P(*a),P(*b),buff=0,color=col,stroke_width=w,max_tip_length_to_length_ratio=0.15,tip_length=0.2)
u1=np.array([10,12]); u2=np.array([15,11]); v1=np.array([3,5]); v2=np.array([4,2]); x=u1+u2

class CambioBase(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        axes=VGroup(Line(P(-2,0),P(30,0),color=GR,stroke_width=2),Line(P(0,-2),P(0,25),color=GR,stroke_width=2))
        xl=Tex(r"soluto $A$ (g)",font_size=24,color=GR).next_to(P(28,0),DOWN,buff=0.12)
        yl=Tex(r"soluto $B$ (g)",font_size=24,color=GR).next_to(P(0,24),RIGHT,buff=0.12)
        self.add(axes,xl,yl)
        X=arrow((0,0),x,AM,7); Xl=MathTex(r"\mathbf x=(25,23)",color=AM,font_size=32).next_to(P(*x),UP,buff=0.1)
        def panel(lines):
            g=VGroup(*[MathTex(t,font_size=32,color=c) if m else Tex(t,font_size=28,color=c) for t,c,m in lines]).arrange(DOWN,aligned_edge=LEFT,buff=0.18)
            b=SurroundingRectangle(g,color=GR,buff=0.22,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.95)
            return VGroup(b,g).to_corner(UR,buff=0.25)
        cur=[None]
        def show(lines,rt=0.6):
            new=panel(lines)
            if cur[0] is None: self.play(FadeIn(new),run_time=rt)
            else: self.play(ReplacementTransform(cur[0],new),run_time=rt)
            cur[0]=new
        # base A
        A1=arrow((0,0),u1,NA); A2=arrow((0,0),u2,NA)
        la1=MathTex(r"\mathbf u_1",color=NA,font_size=32).next_to(P(*u1),LEFT,buff=0.08); la2=MathTex(r"\mathbf u_2",color=NA,font_size=32).next_to(P(*u2),DOWN,buff=0.08)
        self.play(GrowArrow(A1),GrowArrow(A2),FadeIn(la1),FadeIn(la2),run_time=1)
        show([(r"Disoluciones madre $\mathcal A$",NA,False),(r"\mathbf u_1=(10,12),\ \mathbf u_2=(15,11)",BLACK,True),(r"\mathbf x=1\,\mathbf u_1+1\,\mathbf u_2",BLACK,True),(r"[\mathbf x]_{\mathcal A}=(1,\,1)",NA,True)])
        pa=arrow(u1,x,NA,4)
        self.play(GrowArrow(X),FadeIn(Xl),run_time=1); self.play(GrowArrow(pa),run_time=1)
        self.wait(1)
        # base B
        B1=arrow((0,0),v1,VE); B2=arrow((0,0),v2,VE)
        lb1=MathTex(r"\mathbf v_1",color=VE,font_size=32).next_to(P(*v1),LEFT,buff=0.08); lb2=MathTex(r"\mathbf v_2",color=VE,font_size=32).next_to(P(*v2),DOWN,buff=0.08)
        self.play(FadeOut(pa),GrowArrow(B1),GrowArrow(B2),FadeIn(lb1),FadeIn(lb2),run_time=1)
        show([(r"Nuevas disoluciones madre $\mathcal B$",VE,False),(r"\mathbf v_1=(3,5),\ \mathbf v_2=(4,2)",BLACK,True),(r"\text{Escribimos }\mathbf u_1,\mathbf u_2\text{ en la base }\mathcal B",BLACK,True)])
        # u1 = 2 v1 + v2
        s1=arrow((0,0),2*v1,VE,4); s2=arrow(2*v1,u1,VE,4)
        self.play(GrowArrow(s1),run_time=0.8); self.play(GrowArrow(s2),run_time=0.6)
        show([(r"\mathbf u_1=2\,\mathbf v_1+1\,\mathbf v_2",BLACK,True),(r"\Rightarrow\ \text{1.\textordfeminine\ columna: }(2,\,1)",VE,True)])
        self.wait(0.8)
        s3=arrow((0,0),v1,VE,4); s4=arrow(v1,u2,VE,4)
        self.play(FadeOut(s1),FadeOut(s2),run_time=0.4)
        self.play(GrowArrow(s3),run_time=0.6); self.play(GrowArrow(s4),run_time=0.8)
        show([(r"\mathbf u_2=1\,\mathbf v_1+3\,\mathbf v_2",BLACK,True),(r"\Rightarrow\ \text{2.\textordfeminine\ columna: }(1,\,3)",VE,True)])
        self.wait(0.8)
        self.play(FadeOut(s3),FadeOut(s4),run_time=0.4)
        show([(r"(\mathrm{Id})_{\mathcal A\mathcal B}=\begin{pmatrix}2&1\\1&3\end{pmatrix}",BLACK,True),(r"[\mathbf x]_{\mathcal B}=\begin{pmatrix}2&1\\1&3\end{pmatrix}\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}3\\4\end{pmatrix}",BLACK,True)],rt=0.8)
        self.wait(1)
        t1=arrow((0,0),3*v1,VE,4); t2=arrow(3*v1,x,VE,4)
        self.play(GrowArrow(t1),run_time=1); self.play(GrowArrow(t2),run_time=1)
        show([(r"\mathbf x=3\,\mathbf v_1+4\,\mathbf v_2",BLACK,True),(r"\text{misma mezcla, otra receta}",VE,True)])
        self.play(Indicate(X,color=AM,scale_factor=1.04),run_time=1)
        self.wait(3)
