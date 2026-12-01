from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; AM="#b7950b"; MO="#7d3c98"
U=0.95; O=np.array([-2.4,-2.6,0])
def P(v): return O+U*np.array([v[0],v[1],0])
def arrow(a,b,col,w=6):
    return Arrow(P(a),P(b),buff=0,color=col,stroke_width=w,max_tip_length_to_length_ratio=0.2,tip_length=0.2)
u=np.array([1.,3.])
def proj(x,v): return (x@v)/(v@v)*v

class Fourier(Scene):
    def part(self,b1,b2,title,good):
        def panel(lines):
            g=VGroup(*[MathTex(t,font_size=31,color=c) if m else Tex(t,font_size=28,color=c) for t,c,m in lines]).arrange(DOWN,aligned_edge=LEFT,buff=0.18)
            bx=SurroundingRectangle(g,color=GR,buff=0.22,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.95)
            return VGroup(bx,g).to_corner(UR,buff=0.25)
        X=arrow((0,0),u,AM,7); Xl=MathTex(r"\mathbf u",color=AM,font_size=36).next_to(P(u),UP,buff=0.08)
        r1=DashedLine(P(-0.6*b1/np.linalg.norm(b1)*3),P(b1/np.linalg.norm(b1)*5.2),color=AZ,stroke_width=1.5)
        r2=DashedLine(P(-0.6*b2/np.linalg.norm(b2)*3),P(b2/np.linalg.norm(b2)*4.2),color=NA,stroke_width=1.5)
        B1=arrow((0,0),b1,AZ,5); B2=arrow((0,0),b2,NA,5)
        L1=MathTex(r"\mathbf w_1",color=AZ,font_size=32).next_to(P(b1),DOWN,buff=0.08); L2=MathTex(r"\mathbf w_2",color=NA,font_size=32).next_to(P(b2),LEFT,buff=0.08)
        p1,p2=proj(u,b1),proj(u,b2)
        pn=panel([(title,BLACK,False),(rf"\langle\mathbf w_1,\mathbf w_2\rangle={b1@b2:g}",GR,True)])
        self.play(GrowArrow(X),FadeIn(Xl),Create(r1),Create(r2),GrowArrow(B1),GrowArrow(B2),FadeIn(L1),FadeIn(L2),FadeIn(pn),run_time=1.2)
        self.wait(0.6)
        d1=DashedLine(P(u),P(p1),color=AZ,stroke_width=2.5); d2=DashedLine(P(u),P(p2),color=NA,stroke_width=2.5)
        P1=arrow((0,0),p1,AZ,9); P2=arrow((0,0),p2,NA,9)
        self.play(Create(d1),run_time=0.7); self.play(GrowArrow(P1),run_time=0.7)
        self.play(Create(d2),run_time=0.7); self.play(GrowArrow(P2),run_time=0.7)
        c1=(u@b1)/(b1@b1); c2=(u@b2)/(b2@b2)
        pn2=panel([(title,BLACK,False),(rf"\text{{coef. de Fourier: }}{c1:.2f},\ \ {c2:.2f}",BLACK,True),(r"\text{Sumamos las dos sombras:}",BLACK,True)])
        self.play(ReplacementTransform(pn,pn2),run_time=0.5)
        S=arrow(p1,p1+p2,NA,5); S.set_opacity(0.8)
        self.play(GrowArrow(S),run_time=1)
        tot=p1+p2
        dot=Dot(P(tot),color=GR if good else RO,radius=0.08)
        self.play(FadeIn(dot),run_time=0.4)
        if good: msg=Tex(r"Base ortogonal: las sombras suman exactamente $\mathbf u$",color=VE,font_size=30)
        else: msg=Tex(r"Base no ortogonal: las sombras \emph{no} suman $\mathbf u$",color=RO,font_size=30)
        mb=BackgroundRectangle(msg,color=WHITE,fill_opacity=0.95,buff=0.1); grp=VGroup(mb,msg).to_edge(DOWN,buff=0.3)
        self.play(FadeIn(grp),Indicate(dot,scale_factor=1.6,color=VE if good else RO),run_time=1)
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in (X,Xl,r1,r2,B1,B2,L1,L2,d1,d2,P1,P2,S,dot,grp,pn2)],run_time=0.6)

    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        axes=VGroup(Line(P((-2.2,0)),P((5.5,0)),color=GR,stroke_width=1.2),Line(P((0,-1)),P((0,5)),color=GR,stroke_width=1.2))
        self.add(axes)
        self.part(np.array([2.,1.]),np.array([-1.,2.]),r"Base ortogonal $\{\mathbf w_1,\mathbf w_2\}$",True)
        self.part(np.array([2.,0.]),np.array([1.,1.5]),r"Base \emph{no} ortogonal $\{\mathbf w_1,\mathbf w_2\}$",False)
