from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"

U=np.array([2.,0.,1.]); V=np.array([0.,2.,1.])
class Envoltura(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-3,3,1],y_range=[-3,3,1],z_range=[-2.5,2.5,1],x_length=5.4,y_length=5.4,z_length=4.4,
                      axis_config={"color":GR,"stroke_width":2},tips=False)
        self.set_camera_orientation(phi=60*DEGREES,theta=-60*DEGREES,zoom=1.3)
        self.add(ax)
        for t,p in [("x",(3.3,0,0)),("y",(0,3.3,0)),("z",(0,0,2.8))]:
            m=MathTex(t,font_size=36,color=GR).move_to(ax.c2p(*p)); self.add_fixed_orientation_mobjects(m)
        O=ax.c2p(0,0,0)
        P=lambda w: ax.c2p(*w)
        def arrow(w,col): return Arrow3D(O,P(w),color=col,thickness=0.02,height=0.22,base_radius=0.07,resolution=8)
        u=arrow(U,AZ); v=arrow(V,NA)
        tit=Tex(r"Envoltura lineal $\mathcal L(\mathbf u,\mathbf v)=\{\alpha\mathbf u+\beta\mathbf v\}$",font_size=36).to_corner(UL,buff=0.3)
        ley=VGroup(Tex(r"$\mathbf u$",font_size=32,color=AZ),Tex(r"$\mathbf v$",font_size=32,color=NA),
                   Tex(r"$\alpha\mathbf u+\beta\mathbf v$",font_size=32,color=VE)).arrange(DOWN,aligned_edge=LEFT,buff=0.12).to_corner(DL,buff=0.35)
        self.add_fixed_in_frame_mobjects(tit,ley)
        self.play(Create(u),Create(v),run_time=1.5)
        # combinación que recorre el plano
        al=ValueTracker(0.0); be=ValueTracker(0.0)
        W=lambda: al.get_value()*U+be.get_value()*V
        comb=always_redraw(lambda: Arrow3D(O,P(W()),color=VE,thickness=0.02,height=0.2,base_radius=0.065,resolution=8))
        trail=VGroup(); self.add(trail)
        tip=always_redraw(lambda: Dot3D(P(W()),color=VE,radius=0.06))
        self.add(comb,tip)
        def add_dot(m):
            trail.add(Dot3D(P(W()),color=VE,radius=0.035))
        lab=Tex(r"$\alpha,\beta$ cualesquiera $\Rightarrow$ se barre un plano",font_size=32,color=VE).to_corner(DR,buff=0.35)
        self.add_fixed_in_frame_mobjects(lab)
        pts=[(1,0.5),(1.1,-0.8),(-0.6,-1),(-1.1,0.9),(0.4,1.1),(1.2,0.2),(-0.9,-0.2),(0.2,-1.1),(0.5,0.5)]
        trail.add_updater(lambda m: None)
        for a_,b_ in pts:
            self.play(al.animate.set_value(a_),be.animate.set_value(b_),run_time=0.9,rate_func=smooth)
            trail.add(Dot3D(P(W()),color=VE,radius=0.045))
        # plano
        plane=Surface(lambda s,t: P(s*U+t*V),u_range=[-1.2,1.2],v_range=[-1.2,1.2],resolution=(8,8),
                      fill_color=VE,fill_opacity=0.22,stroke_color=VE,stroke_width=0.6,checkerboard_colors=False)
        self.remove(comb,tip)
        self.play(FadeIn(plane),run_time=1.2)
        # w en el plano, z fuera
        w=arrow(0.5*U+0.5*V,'#7d3c98')
        cap1=Tex(r"$\mathbf w=\tfrac12\mathbf u+\tfrac12\mathbf v$ está en el plano: $\mathbf w\in\mathcal L(\mathbf u,\mathbf v)$",font_size=32,color=VE).to_corner(DR,buff=0.35)
        self.remove(lab); self.add_fixed_in_frame_mobjects(cap1)
        self.play(Create(w),run_time=1)
        Z=np.array([-1.,-1.5,1.3])
        z=arrow(Z,RO)
        # proyección: distancia al plano x - y + z = 0 (normal (1,-1,1))
        n=np.array([1.,1.,-2.])/np.sqrt(6); proj=Z-np.dot(Z,n)*n
        dl=DashedLine(P(Z),P(proj),color=RO,dash_length=0.08)
        cap2=Tex(r"$\mathbf z$ se sale del plano: $\mathbf z\notin\mathcal L(\mathbf u,\mathbf v)$",font_size=32,color=RO).to_corner(DR,buff=0.35)
        self.remove(cap1); self.add_fixed_in_frame_mobjects(cap2)
        self.play(Create(z),Create(dl),run_time=1)
        self.wait(1)
        self.move_camera(theta=-150*DEGREES,phi=75*DEGREES,run_time=3)
        self.wait(0.5)
        self.move_camera(theta=-60*DEGREES,phi=60*DEGREES,run_time=2.5)
        self.wait(1.5)
