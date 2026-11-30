from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; AM="#b7950b"
M=[[2,1],[1,1.5]]

class Transfo(Scene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        plane=NumberPlane(x_range=[-12,12,1],y_range=[-9,9,1],x_length=24,y_length=18,
                          background_line_style={"stroke_color":AZ,"stroke_width":1.5,"stroke_opacity":0.55},
                          axis_config={"stroke_color":GR,"stroke_width":2}).shift(LEFT*2.6+DOWN*1.6)
        ghost=plane.copy().set_opacity(0.15)
        u=0.75; O=plane.c2p(0,0)
        def vec(x,y,col): return Arrow(O,plane.c2p(x,y),buff=0,color=col,stroke_width=7,max_tip_length_to_length_ratio=0.18)
        e1=vec(1,0,VE); e2=vec(0,1,RO); xv=vec(1,1,AM)
        dot=Dot(O,color=BLACK,radius=0.06)
        self.add(ghost,plane,e1,e2,xv,dot)
        mat=MathTex(r"A=\begin{pmatrix}2&1\\1&1.5\end{pmatrix}",font_size=40)
        l1=MathTex(r"\mathbf e_1=(1,0)",font_size=34,color=VE)
        l2=MathTex(r"\mathbf e_2=(0,1)",font_size=34,color=RO)
        l3=MathTex(r"\mathbf x=(1,1)",font_size=34,color=AM)
        info=VGroup(mat,l1,l2,l3).arrange(DOWN,aligned_edge=LEFT,buff=0.25); info.set_z_index(11)
        box=SurroundingRectangle(info,color=GR,buff=0.25,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.92)
        pan=VGroup(box,info).to_corner(UR,buff=0.3); pan.set_z_index(10)
        self.add(pan)
        self.wait(1.2)
        # matriz aplicada respecto del origen del plano
        mob=VGroup(plane,e1,e2,xv)
        self.play(ApplyMatrix(np.array(M,dtype=float),mob,about_point=O),run_time=3.5)
        n1=MathTex(r"T(\mathbf e_1)=(2,1)",font_size=34,color=VE)
        n2=MathTex(r"T(\mathbf e_2)=(1,1.5)",font_size=34,color=RO)
        n3=MathTex(r"T(\mathbf x)=(3,2.5)",font_size=34,color=AM)
        for old,new in [(l1,n1),(l2,n2),(l3,n3)]: new.move_to(old,aligned_edge=LEFT)
        nb=SurroundingRectangle(VGroup(mat,n1,n2,n3),color=GR,buff=0.25,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.92).set_z_index(10)
        for n in (n1,n2,n3): n.set_z_index(11)
        self.play(Transform(l1,n1),Transform(l2,n2),Transform(l3,n3),Transform(box,nb),run_time=1)
        # paralelogramo de la suma
        p1=DashedLine(e1.get_end(),xv.get_end(),color=RO,stroke_width=3)
        p2=DashedLine(e2.get_end(),xv.get_end(),color=VE,stroke_width=3)
        self.play(Create(p1),Create(p2),run_time=1)
        cap=Tex(r"Las columnas de $A$ son las im\'agenes de $\mathbf e_1$ y $\mathbf e_2$",font_size=32)
        capb=BackgroundRectangle(cap,color=WHITE,fill_opacity=0.92,buff=0.15)
        VGroup(capb,cap).to_edge(DOWN,buff=0.25); capb.set_z_index(10); cap.set_z_index(11)
        self.play(FadeIn(capb),Write(cap),run_time=1.2)
        self.wait(3)
