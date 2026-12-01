from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; AM="#b7950b"; MO="#7d3c98"
U=1.05; O=np.array([-3.3,-1.6,0])
def P(v): return O+U*np.array([v[0],v[1],0])
def arrow(a,b,col,w=6):
    return Arrow(P(a),P(b),buff=0,color=col,stroke_width=w,max_tip_length_to_length_ratio=0.2,tip_length=0.2)
v1=np.array([2.,1.]); v2=np.array([-1.,1.]); l1,l2=1.5,0.5
x0=v1+v2; Ax=l1*v1+l2*v2

class PDP(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        axes=VGroup(Line(P((-2.5,0)),P((5,0)),color=GR,stroke_width=1.5),Line(P((0,-1.3)),P((0,4)),color=GR,stroke_width=1.5))
        self.add(axes)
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
        X=arrow((0,0),x0,AM,7); Xl=MathTex(r"\mathbf x_0",color=AM,font_size=36).next_to(P(x0),UP,buff=0.08)
        self.play(GrowArrow(X),FadeIn(Xl),run_time=1)
        show([(r"Queremos $A\mathbf x_0$ con $A=PDP^{-1}$",BLACK,False),(r"\mathbf x_0=(1,2)",AM,True)])
        # rectas propias
        r1=DashedLine(P(-1.2*v1),P(2.6*v1),color=VE,stroke_width=2.5); r2=DashedLine(P(-2.2*v2),P(1.7*v2),color=RO,stroke_width=2.5)
        V1=arrow((0,0),v1,VE,5); V2=arrow((0,0),v2,RO,5)
        L1=MathTex(r"\mathbf v_1",color=VE,font_size=32).next_to(P(v1),DOWN,buff=0.1); L2=MathTex(r"\mathbf v_2",color=RO,font_size=32).next_to(P(v2),LEFT,buff=0.1)
        self.play(Create(r1),Create(r2),GrowArrow(V1),GrowArrow(V2),FadeIn(L1),FadeIn(L2),run_time=1.2)
        show([(r"Autovectores: $\mathbf v_1=(2,1)$, $\lambda_1=1.5$;",BLACK,False),(r"$\mathbf v_2=(-1,1)$, $\lambda_2=0.5$",BLACK,False)])
        self.wait(1)
        # paso 1: coordenadas
        show([(r"\textbf{Paso 1:} $P^{-1}\mathbf x_0$ (coordenadas propias)",BLACK,False),(r"\mathbf x_0=1\,\mathbf v_1+1\,\mathbf v_2",BLACK,True),(r"[\mathbf x_0]_{\mathcal V}=P^{-1}\mathbf x_0=(1,\ 1)",BLACK,True)])
        c1=arrow((0,0),v1,'#0b6b2f',9); c2=arrow((0,0),v2,'#a01e12',9)
        d1=DashedLine(P(v1),P(x0),color=GR,stroke_width=2); d2=DashedLine(P(v2),P(x0),color=GR,stroke_width=2)
        self.play(Create(d1),Create(d2),V1.animate.set_opacity(0.25),V2.animate.set_opacity(0.25),run_time=1)
        self.play(GrowArrow(c1),GrowArrow(c2),run_time=1)
        self.wait(1.2)
        # paso 2: reescalado
        show([(r"\textbf{Paso 2:} $D$ reescala cada coordenada",BLACK,False),(r"(1,\ 1)\ \longmapsto\ (1.5\cdot1,\ 0.5\cdot1)=(1.5,\ 0.5)",BLACK,True),(r"\text{se estira en }\mathbf v_1,\ \text{se encoge en }\mathbf v_2",GR,True)])
        self.play(FadeOut(d1),FadeOut(d2),FadeOut(X),FadeOut(Xl),run_time=0.5)
        c1b=arrow((0,0),l1*v1,'#0b6b2f',9); c2b=arrow((0,0),l2*v2,'#a01e12',9)
        self.play(Transform(c1,c1b),Transform(c2,c2b),run_time=2)
        self.wait(1)
        # paso 3: volver
        show([(r"\textbf{Paso 3:} $P$ vuelve a la base can\'onica",BLACK,False),(r"A\mathbf x_0=1.5\,\mathbf v_1+0.5\,\mathbf v_2=(2.5,\ 2)",BLACK,True)])
        e1=DashedLine(P(l1*v1),P(Ax),color=GR,stroke_width=2); e2=DashedLine(P(l2*v2),P(Ax),color=GR,stroke_width=2)
        self.play(Create(e1),Create(e2),run_time=1)
        R=arrow((0,0),Ax,NA,7); Rl=MathTex(r"A\mathbf x_0",color=NA,font_size=36).next_to(P(Ax),UR,buff=0.05)
        self.play(GrowArrow(R),FadeIn(Rl),run_time=1)
        X2=arrow((0,0),x0,AM,5).set_opacity(0.45)
        self.play(FadeIn(X2),run_time=0.6)
        show([(r"A\mathbf x_0=PDP^{-1}\mathbf x_0=(2.5,\ 2)",NA,True),(r"\text{Comprobaci\'on: } A=\tfrac13\begin{pmatrix}3.5&2\\1&2.5\end{pmatrix},\ A\mathbf x_0=(2.5,\,2)",BLACK,True)])
        self.wait(1.2)
        # efecto en todo el plano
        self.play(FadeOut(e1),FadeOut(e2),FadeOut(c1),FadeOut(c2),FadeOut(R),FadeOut(Rl),FadeOut(X2),run_time=0.6)
        Pm=np.column_stack([v1,v2]); A=Pm@np.diag([l1,l2])@np.linalg.inv(Pm)
        grid=VGroup()
        for k in range(-3,4):
            for d,e in ((v1,v2),(v2,v1)):
                a=k*0.6*e-1.6*d; b=k*0.6*e+1.6*d
                grid.add(Line(P(a),P(b),stroke_color=GR,stroke_width=1.2,stroke_opacity=0.5))
        sq=Polygon(P((0,0)),P(v1),P(v1+v2),P(v2),color=AM,fill_color=AM,fill_opacity=0.25,stroke_width=3)
        self.play(FadeIn(grid),FadeIn(sq),run_time=0.8)
        show([(r"En toda la base propia, $A$ solo estira y encoge",BLACK,False),(r"\text{a lo largo de }\mathbf v_1\ (\times1.5)\ \text{y de }\mathbf v_2\ (\times0.5)",GR,True)])
        self.play(ApplyMatrix(A,VGroup(grid,sq),about_point=P((0,0))),run_time=2.5)
        self.wait(3)
