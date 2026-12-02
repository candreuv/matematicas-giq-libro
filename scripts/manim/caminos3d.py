from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; RO="#c0392b"; VE="#1e8449"; GR="#555555"; MO="#7d3c98"; NA="#d35400"
def f(x,y):
    d=x**4+y*y
    return 0.0 if d==0 else 2*x*x*y/d
L=1.2
def g(s): return L*np.sign(s)*abs(s)**1.6   # malla más densa cerca del origen
class Caminos3D(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-1.3,1.3,1],y_range=[-1.3,1.3,1],z_range=[-1.1,1.1,0.5],x_length=5.6,y_length=5.6,z_length=3.6,axis_config={"color":GR,"stroke_width":1.5,"include_ticks":False},tips=False)
        self.set_camera_orientation(phi=64*DEGREES,theta=-118*DEGREES,zoom=1.1)
        surf=Surface(lambda u,v: ax.c2p(g(u),g(v),f(g(u),g(v))),u_range=[-1,1],v_range=[-1,1],resolution=(46,46),fill_opacity=0.7,stroke_width=0.2,stroke_color=WHITE,checkerboard_colors=False)
        surf.set_fill_by_value(axes=ax,colorscale=[(AZ,-1),("#eeeeee",0),(RO,1)],axis=2)
        xl=MathTex("x",font_size=34,color=GR); xl.move_to(ax.c2p(1.5,0,0)); yl=MathTex("y",font_size=34,color=GR); yl.move_to(ax.c2p(0,1.5,0)); zl=MathTex("z",font_size=34,color=GR); zl.move_to(ax.c2p(0,0,1.3))
        self.add(ax); self.add_fixed_orientation_mobjects(xl,yl,zl)
        tit=MathTex(r"z=\frac{2x^2y}{x^4+y^2}",font_size=40).to_corner(UL,buff=0.35)
        self.add_fixed_in_frame_mobjects(tit)
        self.play(Create(surf),run_time=2.5)
        self.begin_ambient_camera_rotation(rate=0.045)
        paths=[(lambda x:0*x,r"y=0",0,VE),(lambda x:x,r"y=x",0,NA),(lambda x:x*x,r"y=x^2",1,RO),(lambda x:-x*x,r"y=-x^2",-1,AZ)]
        rows=VGroup()
        for c,lab,val,col in paths:
            x0=1.0 if lab!="y=x" else 1.0
            def P(x,c=c): return ax.c2p(x,c(x),f(x,c(x)))
            def Q(x,c=c): return ax.c2p(x,c(x),0)
            for s in (1,-1):
                self.add(ParametricFunction(lambda t,s=s: Q(s*t),t_range=[0.001,x0],color=col,stroke_width=2.5).set_stroke(opacity=0.8))
            t=ValueTracker(x0)
            tr=[always_redraw(lambda t=t,s=s,P=P,col=col: ParametricFunction(lambda u: P(s*u),t_range=[max(t.get_value(),0.004),x0],color=col,stroke_width=5)) for s in (1,-1)]
            ds=[always_redraw(lambda t=t,s=s,P=P,col=col: Dot3D(P(s*max(t.get_value(),0.004)),color=col,radius=0.08)) for s in (1,-1)]
            self.add(*tr,*ds)
            self.play(t.animate.set_value(0.004),run_time=2.6,rate_func=smooth)
            mk=Dot3D(ax.c2p(0,0,val),color=col,radius=0.1); self.add(mk); self.remove(*ds)
            row=MathTex(r"\text{por }"+lab+r":\ z\to "+str(val),font_size=32,color=col)
            rows.add(row); rows.arrange(DOWN,aligned_edge=LEFT,buff=0.18).to_corner(UR,buff=0.4)
            self.add_fixed_in_frame_mobjects(row); self.play(FadeIn(row),run_time=0.5)
        seg=Line3D(ax.c2p(0,0,-1),ax.c2p(0,0,1),color=MO,thickness=0.03)
        concl=VGroup(Tex(r"Por todas las rectas el límite es 0,",font_size=30),Tex(r"pero por las parábolas $y=\pm x^2$ vale $\pm1$",font_size=30),MathTex(r"\Rightarrow\ \lim_{(x,y)\to(0,0)}\frac{2x^2y}{x^4+y^2}\ \text{no existe}",font_size=32,color=MO)).arrange(DOWN,aligned_edge=LEFT,buff=0.12)
        concl=VGroup(SurroundingRectangle(concl,color=GR,buff=0.15,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.92),concl).to_corner(DL,buff=0.3)
        self.play(Create(seg),run_time=1)
        self.add_fixed_in_frame_mobjects(concl); self.play(FadeIn(concl),run_time=0.8)
        self.wait(4)
