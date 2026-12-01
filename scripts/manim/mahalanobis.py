from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; AM="#b7950b"; MO="#7d3c98"
U=0.8; O=np.array([-2.6,0.25,0])
def P(v): return O+U*np.array([v[0],v[1],0])
rho=0.8; S=np.array([[1,rho],[rho,1]]); L=np.linalg.cholesky(S); Li=np.linalg.inv(L)
rng=np.random.default_rng(3); Z=rng.standard_normal((260,2)); X=Z@L.T
A=np.array([1.4,1.0]); B=np.array([1.4,-1.0])

class Mahalanobis(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        axes=VGroup(Line(P((-3.4,0)),P((3.4,0)),color=GR,stroke_width=1.5),Line(P((0,-3.4)),P((0,3.4)),color=GR,stroke_width=1.5))
        xl=Tex(r"temperatura (estandarizada)",font_size=22,color=GR).next_to(P((3.4,0)),UP,buff=0.08).shift(LEFT*0.9)
        yl=Tex(r"presi\'on (estandarizada)",font_size=22,color=GR).next_to(P((0,3.4)),RIGHT,buff=0.1)
        self.add(axes,xl,yl)
        pts=VGroup(*[Dot(P(x),radius=0.035,color=AZ,fill_opacity=0.45) for x in X])
        ells=VGroup()
        for r in (1,2,3):
            th=np.linspace(0,2*np.pi,120); circ=np.stack([np.cos(th),np.sin(th)],1)*r; e=circ@L.T
            m=VMobject(stroke_color=AZ,stroke_width=2); m.set_points_smoothly([P(q) for q in e]); ells.add(m)
        cA=Dot(P(A),color=VE,radius=0.1); cB=Dot(P(B),color=RO,radius=0.1)
        lA=MathTex(r"\mathbf x_A",color=VE,font_size=34).next_to(P(A),UR,buff=0.05); lB=MathTex(r"\mathbf x_B",color=RO,font_size=34).next_to(P(B),DR,buff=0.05)
        mu=Dot(P((0,0)),color=BLACK,radius=0.07); mul=MathTex(r"\boldsymbol\mu",font_size=32).next_to(P((0,0)),DL,buff=0.05)
        def panel(lines):
            g=VGroup(*[MathTex(t,font_size=30,color=c) if m else Tex(t,font_size=27,color=c) for t,c,m in lines]).arrange(DOWN,aligned_edge=LEFT,buff=0.18)
            b=SurroundingRectangle(g,color=GR,buff=0.2,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.95)
            return VGroup(b,g).to_corner(UR,buff=0.25)
        cur=[None]
        def show(lines,rt=0.6):
            new=panel(lines)
            if cur[0] is None: self.play(FadeIn(new),run_time=rt)
            else: self.play(ReplacementTransform(cur[0],new),run_time=rt)
            cur[0]=new
        self.play(FadeIn(pts,lag_ratio=0.01),FadeIn(mu),FadeIn(mul),run_time=1.5)
        show([(r"Operaci\'on normal: $T$ y $P$ suben juntas",AZ,False),(r"(correlaci\'on positiva)",GR,False)])
        self.play(Create(ells),run_time=1.5)
        self.play(FadeIn(cA),FadeIn(cB),FadeIn(lA),FadeIn(lB),run_time=0.8)
        circ=Circle(radius=U*np.linalg.norm(A),color=GR,stroke_width=2).move_to(P((0,0))); circ.set_stroke(opacity=0.8)
        circ=DashedVMobject(circ,num_dashes=60)
        self.play(Create(circ),run_time=1)
        show([(r"Distancia eucl\'idea: \emph{la misma}",GR,False),(r"\|\mathbf x_A-\boldsymbol\mu\|=\|\mathbf x_B-\boldsymbol\mu\|=1.72",BLACK,True),(r"\text{pero }\mathbf x_A\text{ sigue la tendencia y }\mathbf x_B\text{ no}",BLACK,True)])
        self.wait(2)
        show([(r"Mahalanobis: deshacemos la correlaci\'on",BLACK,False),(r"\mathbf z\mapsto L^{-1}\mathbf z\quad(\Sigma=LL^T)",BLACK,True)])
        self.play(FadeOut(circ),run_time=0.4)
        pts2=VGroup(*[Dot(P(Li@x),radius=0.035,color=AZ,fill_opacity=0.45) for x in X])
        self.play(Transform(pts,pts2),ApplyMatrix(Li,ells,about_point=P((0,0))),cA.animate.move_to(P(Li@A)),cB.animate.move_to(P(Li@B)),
                  lA.animate.next_to(P(Li@A),UR,buff=0.05),lB.animate.next_to(P(Li@B),RIGHT,buff=0.1),run_time=3)
        dA=np.linalg.norm(Li@A); dB=np.linalg.norm(Li@B)
        show([(r"Ahora las elipses son circunferencias",AZ,False),(rf"d_M(\mathbf x_A)={dA:.2f}\ \ \text{{(normal)}}",VE,True),(rf"d_M(\mathbf x_B)={dB:.2f}\ \ \text{{(an\'omala)}}",RO,True)])
        lnA=Line(P((0,0)),P(Li@A),color=VE,stroke_width=4); lnB=Line(P((0,0)),P(Li@B),color=RO,stroke_width=4)
        self.play(Create(lnA),Create(lnB),run_time=1)
        self.wait(3.5)
