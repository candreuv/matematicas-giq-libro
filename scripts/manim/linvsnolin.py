from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; GR="#555555"; VE="#1e8449"; RO="#c0392b"

def flin(x,y): return 1.2*x+0.6*y, 0.3*x+y
def fnl(x,y):  return x+y, y**2

class LinVsNoLin(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        s=0.72; t=ValueTracker(0)
        centers=[LEFT*3.4+UP*0.15, RIGHT*3.4+UP*0.15]
        X0,X1,Y0,Y1=-4,4,-3,4.4
        def to_scene(c,x,y): return c+np.array([x*s,(y-(Y0+Y1)/2)*s,0])
        ks=np.arange(-2,2.01,0.5); ss=np.linspace(-2,2,70)
        def panel(c,f,tit):
            box=Rectangle(width=(X1-X0)*s,height=(Y1-Y0)*s,color=GR,stroke_width=1.5).move_to(c)
            ax=VGroup(Line(to_scene(c,X0,0),to_scene(c,X1,0),color=GR,stroke_width=1.2),
                      Line(to_scene(c,0,Y0),to_scene(c,0,Y1),color=GR,stroke_width=1.2))
            def grid():
                tt=t.get_value(); g=VGroup()
                for k in ks:
                    for horiz in (True,False):
                        pts=[]
                        for u in ss:
                            x,y=(u,k) if horiz else (k,u)
                            fx,fy=f(x,y); px=(1-tt)*x+tt*fx; py=(1-tt)*y+tt*fy
                            pts.append(to_scene(c,px,py))
                        m=VMobject(stroke_color=AZ if horiz else NA,stroke_width=2.6); m.set_points_as_corners(pts); g.add(m)
                return g
            gr=always_redraw(grid)
            dot=Dot(to_scene(c,0,0),color=BLACK,radius=0.07)
            title=MathTex(tit,font_size=30).next_to(box,UP,buff=0.15)
            return VGroup(box,ax,gr,dot,title)
        p1=panel(centers[0],flin,r"\text{Lineal: }T(x,y)=(1.2x+0.6y,\ 0.3x+y)")
        p2=panel(centers[1],fnl,r"\text{No lineal: }T(x,y)=(x+y,\ y^2)")
        self.add(p1,p2)
        self.wait(1.2)
        self.play(t.animate.set_value(1),run_time=4,rate_func=smooth)
        c1=Tex(r"Las rectas siguen rectas y paralelas; el origen no se mueve",font_size=26,color=VE).next_to(p1[0],DOWN,buff=0.2)
        c2=Tex(r"Las rectas se curvan",font_size=26,color=RO).next_to(p2[0],DOWN,buff=0.2)
        for c in (c1,c2):
            b=BackgroundRectangle(c,color=WHITE,fill_opacity=0.9,buff=0.1); self.play(FadeIn(b),Write(c),run_time=0.8)
        self.wait(3)
