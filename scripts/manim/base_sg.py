from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; MO="#7d3c98"; RO="#c0392b"; VE="#1e8449"; GR="#555555"
A=np.array([2.,0.,1.]); B=np.array([0.,2.,1.]); C=0.5*A+0.5*B; D=A-B

class BaseSG(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-3,3,1],y_range=[-3,3,1],z_range=[-2.5,2.5,1],x_length=5.4,y_length=5.4,z_length=4.4,
                      axis_config={"color":GR,"stroke_width":2},tips=False)
        self.set_camera_orientation(phi=60*DEGREES,theta=-60*DEGREES,zoom=1.15)
        self.add(ax)
        O=ax.c2p(0,0,0); P=lambda w: ax.c2p(*w)
        def arrow(w,col): return Arrow3D(O,P(w),color=col,thickness=0.022,height=0.22,base_radius=0.07,resolution=8)
        plane=Surface(lambda s,t: P(s*A+t*B),u_range=[-1.2,1.2],v_range=[-1.2,1.2],resolution=(8,8),
                      fill_color=VE,fill_opacity=0.25,stroke_color=VE,stroke_width=0.6,checkerboard_colors=False)
        tit=Tex(r"El plano $E$ (por el origen) es un espacio vectorial",font_size=34).to_corner(UL,buff=0.3)
        self.add_fixed_in_frame_mobjects(tit)
        self.play(FadeIn(plane),run_time=1.2)
        va,vb,vc,vd=arrow(A,AZ),arrow(B,NA),arrow(C,MO),arrow(D,RO)
        self.play(Create(va),Create(vb),Create(vc),Create(vd),run_time=1.5)

        def panel(lines):
            g=VGroup(*[Tex(t,font_size=30,color=c) for t,c in lines]).arrange(DOWN,aligned_edge=LEFT,buff=0.16)
            box=SurroundingRectangle(g,color=GR,buff=0.2,corner_radius=0.1,stroke_width=1.5)
            return VGroup(box,g).to_corner(DR,buff=0.3)
        cur=[None]
        def show(lines):
            new=panel(lines)
            if cur[0] is not None: self.remove(cur[0])
            self.add_fixed_in_frame_mobjects(new); cur[0]=new
        ley=VGroup(Tex(r"$\mathbf a$",font_size=32,color=AZ),Tex(r"$\mathbf b$",font_size=32,color=NA),
                   Tex(r"$\mathbf c=\tfrac12\mathbf a+\tfrac12\mathbf b$",font_size=30,color=MO),
                   Tex(r"$\mathbf d=\mathbf a-\mathbf b$",font_size=30,color=RO)).arrange(DOWN,aligned_edge=LEFT,buff=0.1).to_corner(DL,buff=0.3)
        self.add_fixed_in_frame_mobjects(ley)

        show([(r"$S=\{\mathbf a,\mathbf b,\mathbf c,\mathbf d\}$",BLACK),
              (r"$\mathcal L(S)=E$: \textbf{SG} \checkmark",VE),
              (r"\textbf{LD}: sobran vectores",RO)])
        self.wait(2.2)
        # quitar d
        self.play(FadeOut(vd),run_time=0.9)
        show([(r"$S=\{\mathbf a,\mathbf b,\mathbf c\}$",BLACK),
              (r"$\mathcal L(S)=E$: \textbf{SG} \checkmark",VE),
              (r"\textbf{LD}: $\mathbf c$ todavía sobra",RO)])
        self.play(plane.animate.set_fill(opacity=0.38),run_time=0.5); self.play(plane.animate.set_fill(opacity=0.25),run_time=0.5)
        self.wait(1.6)
        # quitar c
        self.play(FadeOut(vc),run_time=0.9)
        show([(r"$S=\{\mathbf a,\mathbf b\}$",BLACK),
              (r"$\mathcal L(S)=E$: \textbf{SG} \checkmark",VE),
              (r"\textbf{LI} \checkmark",VE),
              (r"SG + LI $\Rightarrow$ \textbf{BASE}, $\dim E=2$",AZ)])
        self.play(plane.animate.set_fill(opacity=0.38),run_time=0.5); self.play(plane.animate.set_fill(opacity=0.25),run_time=0.5)
        self.wait(2.6)
        # quitar b
        self.play(FadeOut(vb),plane.animate.set_fill(color=GR,opacity=0.10).set_stroke(color=GR,opacity=0.3),run_time=1.2)
        line=Line3D(P(-1.3*A),P(1.3*A),color=VE,thickness=0.03)
        show([(r"$S=\{\mathbf a\}$",BLACK),
              (r"\textbf{LI} \checkmark",VE),
              (r"$\mathcal L(S)$ es una recta $\ne E$",RO),
              (r"no es SG de $E$",RO)])
        self.play(Create(line),run_time=1)
        self.wait(1.2)
        self.move_camera(theta=-130*DEGREES,phi=70*DEGREES,run_time=2.5)
        self.move_camera(theta=-60*DEGREES,phi=60*DEGREES,run_time=2)
        show([(r"\textbf{Resumen}",BLACK),
              (r"$\{\mathbf a,\mathbf b,\mathbf c,\mathbf d\}$: SG + LD",GR),
              (r"$\{\mathbf a,\mathbf b,\mathbf c\}$: SG + LD",GR),
              (r"$\{\mathbf a,\mathbf b\}$: SG + LI = \textbf{base}",AZ),
              (r"$\{\mathbf a\}$: LI, no SG (recta)",GR)])
        self.wait(2.5)
