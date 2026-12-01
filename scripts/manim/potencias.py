from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; AM="#b7950b"
U=0.62; O=np.array([-4.6,-1.7,0])
def P(v): return O+U*np.array([v[0],v[1],0])
def arrow(a,b,col,w=6):
    return Arrow(P(a),P(b),buff=0,color=col,stroke_width=w,max_tip_length_to_length_ratio=0.2,tip_length=0.18)
v1=np.array([2.,1.]); v2=np.array([-1.,1.])

class Potencias(Scene):
    def run(self,l1,l2,K,title,concl,s=1.0):
        x0=v1+v2
        def panel(lines):
            g=VGroup(*[MathTex(t,font_size=32,color=c) if m else Tex(t,font_size=28,color=c) for t,c,m in lines]).arrange(DOWN,aligned_edge=LEFT,buff=0.18)
            b=SurroundingRectangle(g,color=GR,buff=0.22,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.95)
            return VGroup(b,g).to_corner(UR,buff=0.25)
        cur=[None]
        def show(lines,rt=0.5):
            new=panel(lines)
            if cur[0] is None: self.play(FadeIn(new),run_time=rt)
            else: self.play(ReplacementTransform(cur[0],new),run_time=rt)
            cur[0]=new
        dots=VGroup(); trail=VGroup()
        prev=None; objs=None
        for k in range(K+1):
            a,b=l1**k,l2**k
            A_,B_=s*a,s*b
            xk=A_*v1+B_*v2
            c1=arrow((0,0),A_*v1,VE,6); c2=arrow((0,0),B_*v2,RO,6)
            d1=DashedLine(P(A_*v1),P(xk),color=GR,stroke_width=1.5); d2=DashedLine(P(B_*v2),P(xk),color=GR,stroke_width=1.5)
            X=arrow((0,0),xk,AM,6)
            dot=Dot(P(xk),color=AM,radius=0.06)
            lab=MathTex(rf"\mathbf x_{{{k}}}",color=AM,font_size=26).next_to(P(xk),UP,buff=0.06)
            lines=[(title,BLACK,False),(r"\mathbf x_k=A^k\mathbf x_0=\alpha_1\lambda_1^k\,\mathbf v_1+\alpha_2\lambda_2^k\,\mathbf v_2",BLACK,True),
                   (rf"k={k}:\ \ \lambda_1^{{k}}={a:.2f},\ \ \lambda_2^{{k}}={b:.3f}",BLACK,True)]
            new=VGroup(c1,c2,d1,d2,X,lab)
            if objs is None:
                self.play(FadeIn(new),FadeIn(dot),run_time=0.8); show(lines)
            else:
                trail.add(Line(prev,P(xk),color=AM,stroke_width=2,stroke_opacity=0.6))
                self.play(Transform(objs,new),FadeIn(dot),Create(trail[-1]),run_time=0.9); show(lines,0.3)
            dots.add(dot)
            if objs is None: objs=new
            prev=P(xk)
            self.wait(0.35)
        show([(title,BLACK,False),(concl,GR,False)],0.6)
        self.wait(2.5)
        self.play(FadeOut(objs),FadeOut(dots),FadeOut(trail),FadeOut(cur[0]),run_time=0.6)

    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        axes=VGroup(Line(P((-2.5,0)),P((15,0)),color=GR,stroke_width=1.5),Line(P((0,-1.2)),P((0,8)),color=GR,stroke_width=1.5))
        r1=DashedLine(P(-0.8*v1),P(8*v1),color=VE,stroke_width=2); r2=DashedLine(P(-1.2*v2),P(3.6*v2),color=RO,stroke_width=2)
        L1=MathTex(r"\mathbf v_1",color=VE,font_size=30).next_to(P(7.5*v1),DOWN,buff=0.1); L2=MathTex(r"\mathbf v_2",color=RO,font_size=30).next_to(P(3.4*v2),LEFT,buff=0.1)
        self.add(axes,r1,r2,L1,L2)
        self.run(1.25,0.5,7,r"Caso 1: $\lambda_1=1.25>1$, $\lambda_2=0.5$",r"La parte de $\mathbf v_2$ se apaga; la de $\mathbf v_1$ crece sin l\'imite:\\ inestable, y la direcci\'on tiende a la de $\mathbf v_1$.")
        self.run(1.0,0.5,7,r"Caso 2: $\lambda_1=1$, $\lambda_2=0.5$",r"La parte de $\mathbf v_2$ se apaga y la de $\mathbf v_1$ se mantiene:\\ el sistema tiende a un equilibrio en la recta de $\mathbf v_1$.",s=3.0)
        self.wait(1)
