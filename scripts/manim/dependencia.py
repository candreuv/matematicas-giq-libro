from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; MO="#7d3c98"; VE="#1e8449"; RO="#c0392b"; GR="#555555"
U=np.array([2.,0.,0.3]); V=np.array([0.4,2.,0.])
W0=np.array([0.4,0.6,2.0]); W1=0.5*U+0.5*V

class Dependencia(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-0.5,3,1],y_range=[-0.5,3,1],z_range=[-0.5,2.5,1],x_length=4.2,y_length=4.2,z_length=3.6,
                      axis_config={"color":GR,"stroke_width":2},tips=False)
        self.set_camera_orientation(phi=65*DEGREES,theta=-50*DEGREES,zoom=1.35,frame_center=ax.c2p(1,1,0.6))
        self.add(ax)
        O=ax.c2p(0,0,0); P=lambda w: ax.c2p(*w)
        t=ValueTracker(0.0)
        Wt=lambda: (1-t.get_value())*W0+t.get_value()*W1
        def arrow(w,col): return Arrow3D(O,P(w),color=col,thickness=0.02,height=0.2,base_radius=0.065,resolution=8)
        def para():
            w=Wt(); c=[np.zeros(3),U,V,w]
            verts=lambda a,b,cc: [P(x) for x in (a,a+b,a+b+cc,a+cc)]
            faces=VGroup()
            for a,b,cc in [(np.zeros(3),U,V),(w,U,V),(np.zeros(3),U,w),(V,U,w),(np.zeros(3),V,w),(U,V,w)]:
                faces.add(Polygon(*verts(a,b,cc),fill_color=VE,fill_opacity=0.18,stroke_color=VE,stroke_width=1.2))
            return faces
        box=always_redraw(para)
        u=arrow(U,AZ); v=arrow(V,NA); w=always_redraw(lambda: arrow(Wt(),MO))
        plane=Surface(lambda s,r: P(s*U+r*V),u_range=[-0.2,1.4],v_range=[-0.2,1.4],resolution=(6,6),
                      fill_color=GR,fill_opacity=0.12,stroke_color=GR,stroke_width=0.4,checkerboard_colors=False)
        tit=Tex(r"Volumen del paralelepípedo $=|\det(\mathbf u,\mathbf v,\mathbf w)|$",font_size=34).to_corner(UL,buff=0.3)
        ley=VGroup(Tex(r"$\mathbf u$",font_size=32,color=AZ),Tex(r"$\mathbf v$",font_size=32,color=NA),
                   Tex(r"$\mathbf w$",font_size=32,color=MO),Tex(r"plano $\mathcal L(\mathbf u,\mathbf v)$",font_size=30,color=GR)).arrange(DOWN,aligned_edge=LEFT,buff=0.1).to_corner(DL,buff=0.35)
        self.add_fixed_in_frame_mobjects(tit,ley)
        self.add(plane,box,u,v,w)
        M=lambda: abs(np.linalg.det(np.column_stack([U,V,Wt()])))
        def label(txt,col):
            return Tex(txt,font_size=34,color=col).to_corner(UR,buff=0.35)
        cur=label(rf"Volumen $={M():.2f}$: LI",VE); self.add_fixed_in_frame_mobjects(cur)
        self.wait(1.2)
        steps=[0.25,0.5,0.75,0.9,1.0]
        for s in steps:
            self.play(t.animate.set_value(s),run_time=1.1,rate_func=smooth)
            vol=M()
            new=label(rf"Volumen $={vol:.2f}$: LI",VE) if vol>1e-6 else label(r"Volumen $=0$: \textbf{LD}",RO)
            self.remove(cur); self.add_fixed_in_frame_mobjects(new); cur=new
            self.wait(0.3)
        cap=Tex(r"$\mathbf w=\tfrac12\mathbf u+\tfrac12\mathbf v\in\mathcal L(\mathbf u,\mathbf v)$: el paralelepípedo se aplasta",font_size=32,color=RO).to_corner(DR,buff=0.35)
        self.add_fixed_in_frame_mobjects(cap)
        self.move_camera(theta=-15*DEGREES,phi=80*DEGREES,run_time=2.5)
        self.wait(0.8)
        self.move_camera(theta=-50*DEGREES,phi=65*DEGREES,run_time=2)
        self.wait(1.5)
