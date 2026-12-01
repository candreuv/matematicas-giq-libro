from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"
Cs=np.array([1,2,3,4.]); vs=np.array([2.1,4.1,6.0,7.9])
def S(k): return float(((vs-k*Cs)**2).sum())
KS=59.9/30
class Residuos(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=Axes(x_range=[0,4.6,1],y_range=[0,10,2],x_length=5.4,y_length=5.6,axis_config={"color":GR,"stroke_width":2,"include_numbers":True,"font_size":22,"decimal_number_config":{"color":GR,"num_decimal_places":0}},tips=False).to_edge(LEFT,buff=0.6).shift(DOWN*0.2)
        xl=MathTex("C",font_size=30,color=GR).next_to(ax.x_axis,RIGHT,buff=0.1)
        yl=MathTex("v",font_size=30,color=GR).next_to(ax.y_axis,UP,buff=0.1)
        k=ValueTracker(1.4)
        def col(): return VE if abs(k.get_value()-KS)<0.02 else RO
        line=always_redraw(lambda: Line(ax.c2p(0,0),ax.c2p(4.6,4.6*k.get_value()) if 4.6*k.get_value()<=10 else ax.c2p(10/k.get_value(),10),color=AZ,stroke_width=4))
        def sqs():
            g=VGroup()
            for c,v in zip(Cs,vs):
                a=ax.c2p(c,v); b=ax.c2p(c,k.get_value()*c)
                s=abs(a[1]-b[1])
                sq=Polygon(a,b,b+RIGHT*s,a+RIGHT*s,stroke_width=1.5,stroke_color=NA,fill_color=NA,fill_opacity=0.35)
                g.add(sq,Line(a,b,color=col(),stroke_width=4))
            return g
        Q=always_redraw(sqs)
        dots=VGroup(*[Dot(ax.c2p(c,v),color=BLACK,radius=0.07) for c,v in zip(Cs,vs)])
        lab=always_redraw(lambda: VGroup(MathTex(r"v=",font_size=32,color=AZ),DecimalNumber(k.get_value(),num_decimal_places=3,font_size=32,color=AZ),MathTex(r"\,C",font_size=32,color=AZ)).arrange(RIGHT,buff=0.08).next_to(ax.c2p(0.3,9.6),RIGHT,buff=0))
        gx=Axes(x_range=[1.4,2.6,0.2],y_range=[0,11,2],x_length=4.6,y_length=4.2,axis_config={"color":GR,"stroke_width":1.5,"include_numbers":False},tips=False).to_edge(RIGHT,buff=0.6).shift(DOWN*0.5)
        gxl=MathTex("k",font_size=30,color=GR).next_to(gx.x_axis,RIGHT,buff=0.1)
        gyl=Tex(r"suma de cuadrados $\sum r_i^2$",font_size=26,color=NA).next_to(gx,UP,buff=0.15)
        curve=gx.plot(S,x_range=[1.4,2.6],color=GR,stroke_width=2.5)
        gd=always_redraw(lambda: Dot(gx.c2p(k.get_value(),S(k.get_value())),color=col(),radius=0.09))
        num=always_redraw(lambda: VGroup(MathTex(r"\|\mathbf r\|^2=",font_size=32),DecimalNumber(S(k.get_value()),num_decimal_places=3,font_size=32,color=col())).arrange(RIGHT,buff=0.1).next_to(gyl,UP,buff=0.3))
        self.add(ax,xl,yl,Q,line,dots,lab,gx,gxl,gyl,curve,gd,num)
        self.wait(0.5)
        self.play(k.animate.set_value(2.6),run_time=4.5,rate_func=linear)
        self.play(k.animate.set_value(1.6),run_time=3,rate_func=smooth)
        self.play(k.animate.set_value(KS),run_time=2.5,rate_func=smooth)
        kl=MathTex(r"k^*=\tfrac{59.9}{30}\approx 1.997",font_size=32,color=VE).next_to(gx.c2p(KS,0),DOWN,buff=0.2)
        vl=DashedLine(gx.c2p(KS,0),gx.c2p(KS,S(KS)),color=VE)
        self.play(FadeIn(kl),Create(vl),run_time=0.8)
        self.wait(2.5)
