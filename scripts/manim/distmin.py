from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; AM="#b7950b"; MO="#7d3c98"
U=1.0; O=np.array([-4.3,-1.6,0])
def P(v): return O+U*np.array([v[0],v[1],0])
w=np.array([2.,1.]); wh=w/np.linalg.norm(w); u=np.array([1.,3.]); p=(u@w)/(w@w)*w

class DistMin(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        F=Line(P(-1.0*w),P(2.3*w),color=AZ,stroke_width=4)
        Fl=MathTex(r"F",color=AZ,font_size=40).next_to(P(2.3*w),UP,buff=0.1)
        Uv=Arrow(P((0,0)),P(u),buff=0,color=NA,stroke_width=6,tip_length=0.22)
        Ul=MathTex(r"\mathbf u",color=NA,font_size=38).next_to(P(u),UP,buff=0.08)
        self.add(F,Fl,Uv,Ul,Dot(P((0,0)),color=BLACK,radius=0.05))
        t=ValueTracker(-0.6)
        def vv(): return t.get_value()*w
        V=always_redraw(lambda: Dot(P(vv()),color=MO,radius=0.09))
        Vl=always_redraw(lambda: MathTex(r"\mathbf v",color=MO,font_size=34).next_to(P(vv()),DOWN,buff=0.12))
        def dist(): return float(np.linalg.norm(u-vv()))
        def col(): return VE if abs(t.get_value()-1.0)<0.03 else RO
        S=always_redraw(lambda: DashedLine(P(vv()),P(u),color=col(),stroke_width=3.5))
        # grafica d(t)
        gx=Axes(x_range=[-0.6,2.2,0.5],y_range=[0,4.2,1],x_length=4.2,y_length=3.0,axis_config={"color":GR,"stroke_width":1.5,"include_ticks":False},tips=False).to_corner(DR,buff=0.5).shift(UP*0.2)
        gl1=Tex(r"posici\'on de $\mathbf v$ en $F$",font_size=24,color=GR).next_to(gx,DOWN,buff=0.1)
        gl2=MathTex(r"\|\mathbf u-\mathbf v\|",font_size=28,color=GR).next_to(gx,UP,buff=0.05).align_to(gx,LEFT)
        curve=gx.plot(lambda s: float(np.linalg.norm(u-s*w)),x_range=[-0.6,2.2],color=GR,stroke_width=2.5)
        gd=always_redraw(lambda: Dot(gx.c2p(t.get_value(),dist()),color=col(),radius=0.08))
        num=always_redraw(lambda: VGroup(MathTex(r"d(\mathbf u,\mathbf v)=",font_size=34),DecimalNumber(dist(),num_decimal_places=3,font_size=34,color=col())).arrange(RIGHT,buff=0.12).to_corner(UR,buff=0.45))
        self.add(gx,gl1,gl2,curve,S,V,Vl,gd,num)
        self.wait(0.6)
        self.play(t.animate.set_value(2.0),run_time=4,rate_func=there_and_back_with_pause if False else smooth)
        self.play(t.animate.set_value(1.0),run_time=2.5)
        # en el minimo
        sq=VMobject(stroke_color=BLACK,stroke_width=2)
        a=0.22; n=(u-p)/np.linalg.norm(u-p)
        sq.set_points_as_corners([P(p+a*wh),P(p+a*wh+a*n),P(p+a*n)])
        pl=MathTex(r"\mathbf p_F(\mathbf u)",color=VE,font_size=32).next_to(P(p),RIGHT,buff=0.3).shift(DOWN*0.35)
        self.play(Create(sq),FadeIn(pl),run_time=0.8)
        msg=Tex(r"La distancia m\'inima se alcanza en la proyecci\'on ortogonal:\\ all\'i el segmento es perpendicular a $F$ (Pit\'agoras)",font_size=28,color=VE)
        mb=BackgroundRectangle(msg,color=WHITE,fill_opacity=0.95,buff=0.1); VGroup(mb,msg).to_edge(DOWN,buff=0.25).shift(LEFT*2.5)
        self.play(FadeIn(mb),Write(msg),run_time=1.5)
        self.wait(3)
