from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; RO="#c0392b"; VE="#1e8449"; GR="#555555"; MO="#7d3c98"; NA="#d35400"
def f(x,y): return x*y/(x*x+y*y)
class Caminos3D(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-1.6,1.6,1],y_range=[-1.6,1.6,1],z_range=[-0.7,0.7,0.5],x_length=5.4,y_length=5.4,z_length=3.4,axis_config={"color":GR,"stroke_width":1.5,"include_ticks":False},tips=False)
        self.set_camera_orientation(phi=62*DEGREES,theta=-55*DEGREES,zoom=1.3)
        ax.shift(DOWN*0.0)
        R=1.5
        surf=Surface(lambda u,v: ax.c2p(u*np.cos(v),u*np.sin(v),np.sin(2*v)/2),u_range=[0.03,R],v_range=[0,TAU],resolution=(8,48),fill_opacity=0.55,stroke_width=0.3,stroke_color=WHITE,checkerboard_colors=False)
        surf.set_fill_by_value(axes=ax,colorscale=[(AZ,-0.5),("#e8e8e8",0),(RO,0.5)],axis=2)
        xl=MathTex("x",font_size=34,color=GR); xl.move_to(ax.c2p(1.85,0,0)); yl=MathTex("y",font_size=34,color=GR); yl.move_to(ax.c2p(0,1.85,0)); zl=MathTex("z",font_size=34,color=GR); zl.move_to(ax.c2p(0,0,0.85))
        self.add(ax); self.add_fixed_orientation_mobjects(xl,yl,zl)
        tit=MathTex(r"z=\frac{xy}{x^2+y^2}",font_size=40).to_corner(UL,buff=0.35)
        self.add_fixed_in_frame_mobjects(tit)
        self.play(Create(surf),run_time=2)
        self.begin_ambient_camera_rotation(rate=0.07)
        paths=[(0.0,r"y=0",0.0,VE),(1.0,r"y=x",0.5,RO),(-1.0,r"y=-x",-0.5,AZ),(3.0,r"y=3x",0.3,NA)]
        rows=VGroup()
        panel_anchor=UR
        for m,lab,val,col in paths:
            th=np.arctan(m)
            def P(t,th=th,s=1): return ax.c2p(s*t*np.cos(th),s*t*np.sin(th),np.sin(2*th)/2)
            def Q(t,th=th,s=1): return ax.c2p(s*t*np.cos(th),s*t*np.sin(th),0)
            for s in (1,-1):
                ground=DashedLine(Q(R,s=s),Q(0,s=s),color=col,stroke_width=2.5)
                self.add(ground)
            t=ValueTracker(R)
            d1=always_redraw(lambda t=t,P=P,col=col: Dot3D(P(t.get_value()),color=col,radius=0.08))
            d2=always_redraw(lambda t=t,P=P,col=col: Dot3D(P(t.get_value(),s=-1),color=col,radius=0.08))
            tr1=always_redraw(lambda t=t,P=P,col=col: Line(P(R),P(max(t.get_value(),0.03)),color=col,stroke_width=5))
            tr2=always_redraw(lambda t=t,P=P,col=col: Line(P(R,s=-1),P(max(t.get_value(),0.03),s=-1),color=col,stroke_width=5))
            row=MathTex(r"\text{por }"+lab+r":\ z\to "+(f"{val:.1f}" if val!=0 else "0"),font_size=32,color=col)
            rows.add(row)
            rows.arrange(DOWN,aligned_edge=LEFT,buff=0.18).to_corner(UR,buff=0.4)
            self.add(d1,d2,tr1,tr2)
            self.play(t.animate.set_value(0.03),run_time=2.2,rate_func=smooth)
            # marca de altura en el eje z
            mk=Dot3D(ax.c2p(0,0,val),color=col,radius=0.09)
            self.add(mk)
            self.add_fixed_in_frame_mobjects(row); self.play(FadeIn(row),run_time=0.5)
            self.remove(d1,d2)
        seg=Line3D(ax.c2p(0,0,-0.5),ax.c2p(0,0,0.5),color=MO,thickness=0.03)
        concl=VGroup(MathTex(r"\text{Cerca de }(0,0)\text{ la superficie toma}",font_size=30),MathTex(r"\text{todos los valores entre }-\tfrac12\text{ y }\tfrac12",font_size=30),MathTex(r"\Rightarrow\ \lim_{(x,y)\to(0,0)}\frac{xy}{x^2+y^2}\ \text{no existe}",font_size=32,color=MO)).arrange(DOWN,aligned_edge=LEFT,buff=0.12)
        concl=VGroup(SurroundingRectangle(concl,color=GR,buff=0.15,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.92),concl).to_corner(DL,buff=0.3)
        self.play(Create(seg),run_time=1)
        self.add_fixed_in_frame_mobjects(concl); self.play(FadeIn(concl),run_time=0.8)
        self.wait(4)
