from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; MO="#7d3c98"
v1=np.array([2.,0.4,0.]); v2=np.array([1.8,1.3,0.2]); v3=np.array([1.4,0.7,1.3])
def pr(x,y): return (x@y)/(y@y)*y
u1=v1; p21=pr(v2,u1); u2=v2-p21
p31=pr(v3,u1); p32=pr(v3,u2); u3=v3-p31-p32
def ang(a,b): return np.degrees(np.arccos(a@b/np.linalg.norm(a)/np.linalg.norm(b)))

class GramSchmidt(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        S=1.7
        ax=ThreeDAxes(x_range=[-1,2.5,1],y_range=[-1,2,1],z_range=[-0.5,1.5,1],x_length=3.5*S,y_length=3*S,z_length=2*S,
                      axis_config={"color":GR,"stroke_width":1.5},tips=False)
        self.set_camera_orientation(phi=65*DEGREES,theta=-70*DEGREES,zoom=1.55)
        ax.shift(-ax.c2p(1.0,0.6,0.45))
        self.add(ax)
        O=ax.c2p(0,0,0); P=lambda w: ax.c2p(*w)
        def arr(w,col,start=None,th=0.025):
            a=P(start) if start is not None else O
            return Arrow3D(a,P(np.array(w)+(np.array(start) if start is not None else 0)),color=col,thickness=th,height=0.2,base_radius=0.065,resolution=8)
        cur=[None]
        def panel(lines):
            g=VGroup(*[MathTex(t,font_size=32,color=c) if m else Tex(t,font_size=30,color=c) for t,c,m in lines]).arrange(DOWN,aligned_edge=LEFT,buff=0.16)
            box=SurroundingRectangle(g,color=GR,buff=0.2,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.9)
            return VGroup(box,g).to_corner(UL,buff=0.3)
        def show(lines):
            new=panel(lines)
            if cur[0] is not None: self.remove(cur[0])
            self.add_fixed_in_frame_mobjects(new); cur[0]=new
        A1,A2,A3=arr(v1,AZ),arr(v2,NA),arr(v3,MO)
        def lab(t,w,col):
            m=MathTex(t,font_size=36,color=col); m.move_to(P(np.array(w)*1.18)); self.add_fixed_orientation_mobjects(m); return m
        L1=lab(r"\mathbf v_1",v1,AZ); L2=lab(r"\mathbf v_2",v2,NA); L3=lab(r"\mathbf v_3",v3,MO)
        show([(r"Base de partida: $\mathbf v_1,\mathbf v_2,\mathbf v_3$",BLACK,False),(rf"\text{{ángulos: }}\widehat{{\mathbf v_1\mathbf v_2}}={ang(v1,v2):.0f}^\circ,\ \widehat{{\mathbf v_1\mathbf v_3}}={ang(v1,v3):.0f}^\circ,\ \widehat{{\mathbf v_2\mathbf v_3}}={ang(v2,v3):.0f}^\circ",RO,True),(r"(muy lejos de ser perpendiculares)",GR,False)])
        self.play(Create(A1),Create(A2),Create(A3),FadeIn(L1),FadeIn(L2),FadeIn(L3),run_time=1.5)
        self.begin_ambient_camera_rotation(rate=0.05)
        self.wait(2)
        # paso 1
        show([(r"Paso 1",BLACK,False),(r"\mathbf u_1=\mathbf v_1",AZ,True)])
        M1=MathTex(r"\mathbf u_1",font_size=36,color=AZ).move_to(L1); self.add_fixed_orientation_mobjects(M1); M1.set_opacity(0)
        self.play(Indicate(A1,color=AZ,scale_factor=1.0),L1.animate.set_opacity(0),M1.animate.set_opacity(1),run_time=1.2)
        self.wait(1)
        # paso 2
        show([(r"Paso 2",BLACK,False),(r"\mathbf u_2=\mathbf v_2-\mathbf p_{\mathbf u_1}(\mathbf v_2)",VE,True)])
        Pr=arr(p21,'#f0a875',th=0.02); 
        dl=DashedLine(P(v2),P(p21),color=GR,stroke_width=2.5)
        self.play(Create(Pr),Create(dl),run_time=1.2)
        U2=arr(u2,VE)
        M2=MathTex(r"\mathbf u_2",font_size=36,color=VE); M2.move_to(P(u2*1.18)); self.add_fixed_orientation_mobjects(M2); M2.set_opacity(0)
        self.play(TransformFromCopy(A2,U2),FadeOut(A2),L2.animate.set_opacity(0),M2.animate.set_opacity(1),run_time=1.8)
        self.wait(1.2)
        self.play(FadeOut(Pr),FadeOut(dl),run_time=0.6)
        # paso 3
        show([(r"Paso 3",BLACK,False),(r"\mathbf u_3=\mathbf v_3-\mathbf p_{\mathbf u_1}(\mathbf v_3)-\mathbf p_{\mathbf u_2}(\mathbf v_3)",RO,True)])
        n1=u1/np.linalg.norm(u1); n2=u2/np.linalg.norm(u2)
        plane=Surface(lambda s,t: P(s*n1+t*n2),u_range=[-0.6,2.4],v_range=[-0.6,1.8],resolution=(6,6),
                      fill_color=AZ,fill_opacity=0.18,stroke_color=AZ,stroke_width=0.4,checkerboard_colors=False)
        self.play(FadeIn(plane),run_time=1)
        pF=p31+p32
        Pr3=arr(pF,'#b98fcf',th=0.02); 
        dl3=DashedLine(P(v3),P(pF),color=GR,stroke_width=2.5)
        self.play(Create(Pr3),Create(dl3),run_time=1.2)
        U3=arr(u3,RO)
        M3=MathTex(r"\mathbf u_3",font_size=36,color=RO); M3.move_to(P(u3*1.18)); self.add_fixed_orientation_mobjects(M3); M3.set_opacity(0)
        self.play(TransformFromCopy(A3,U3),FadeOut(A3),L3.animate.set_opacity(0),M3.animate.set_opacity(1),run_time=1.8)
        self.wait(1.2)
        self.play(FadeOut(Pr3),FadeOut(dl3),FadeOut(plane),run_time=0.8)
        show([(r"Base ortogonal: todos los ángulos son de $90^\circ$",BLACK,False),(r"\mathbf u_1\perp\mathbf u_2,\quad \mathbf u_1\perp\mathbf u_3,\quad \mathbf u_2\perp\mathbf u_3",BLACK,True)])
        # marcas de angulo recto
        def corner(a,b,s=0.18):
            a=a/np.linalg.norm(a)*s; b=b/np.linalg.norm(b)*s
            return VMobject(stroke_color=BLACK,stroke_width=2).set_points_as_corners([P(a),P(a+b),P(b)])
        marks=VGroup(corner(u1,u2),corner(u1,u3),corner(u2,u3))
        self.play(Create(marks),run_time=1)
        self.wait(4)
        self.stop_ambient_camera_rotation()
