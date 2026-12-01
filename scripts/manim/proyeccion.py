from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; RO="#c0392b"; GR="#555555"; MO="#7d3c98"
a1=np.array([1.,1,1]); a2=np.array([-1.,1,2]); b=np.array([7.,7,21])
A=np.c_[a1,a2]; xs=np.linalg.solve(A.T@A,A.T@b); p=A@xs; r=b-p
sc=0.2
class Proyeccion(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        self.set_camera_orientation(phi=72*DEGREES,theta=-10*DEGREES,zoom=1.05)
        cen=np.array([6,8,11.])*sc
        P=lambda w: np.array(w,dtype=float)*sc-cen
        ax=ThreeDAxes(x_range=[0,14,2],y_range=[0,16,2],z_range=[0,22,2],x_length=14*sc,y_length=16*sc,z_length=22*sc,axis_config={"color":GR,"stroke_width":1.2},tips=False)
        ax.shift(P((0,0,0))-ax.c2p(0,0,0))
        self.add(ax)
        corners=[s*a1+t*a2 for s,t in [(0,-2),(13,-2),(13,6),(0,6)]]
        plane=Polygon(*[P(c) for c in corners],fill_color=GR,fill_opacity=0.18,stroke_color=GR,stroke_width=1)
        cur=[None]
        def show(lines):
            g=VGroup(*[MathTex(t,font_size=30,color=c) if m else Tex(t,font_size=28,color=c) for t,c,m in lines]).arrange(DOWN,aligned_edge=LEFT,buff=0.15)
            box=SurroundingRectangle(g,color=GR,buff=0.2,corner_radius=0.1,stroke_width=1.5,fill_color=WHITE,fill_opacity=0.92)
            new=VGroup(box,g).to_corner(UL,buff=0.3)
            if cur[0] is not None: self.remove(cur[0])
            self.add_fixed_in_frame_mobjects(new); cur[0]=new
        def arr(s,e,col,th=0.02):
            return Arrow3D(P(s),P(e),color=col,thickness=th,height=0.18,base_radius=0.06,resolution=8)
        def lab(t,w,col,d=np.zeros(3)):
            m=MathTex(t,font_size=32,color=col); m.move_to(P(w)+d); self.add_fixed_orientation_mobjects(m); return m
        O=(0,0,0)
        A1=arr(O,4*a1,AZ); A2=arr(O,4*a2,AZ)
        show([(r"Columnas de $A$: \ $\mathbf a_1=(1,1,1)$, \ $\mathbf a_2=(-1,1,2)$",AZ,False),(r"$\operatorname{Col}(A)$: todas las predicciones $A\mathbf x$",GR,False)])
        self.play(FadeIn(plane),Create(A1),Create(A2),run_time=1.5)
        L1=lab(r"\mathbf a_1",4.6*a1,AZ); L2=lab(r"\mathbf a_2",4.6*a2,AZ); Lc=lab(r"\operatorname{Col}(A)",12*a1-1*a2,GR)
        self.wait(1)
        B=arr(O,b,NA,0.025); LB=lab(r"\mathbf b=(7,7,21)",b,NA,np.array([0,0,0.3]))
        show([(r"Datos $\mathbf b=(7,7,21)$: fuera del plano",NA,False),(r"$\Rightarrow$ $A\mathbf x=\mathbf b$ es incompatible",RO,False)])
        self.play(Create(B),FadeIn(LB),run_time=1.5)
        self.begin_ambient_camera_rotation(rate=0.038)
        self.wait(1)
        st=ValueTracker(0)
        path=[np.array([4.,7]),np.array([13.,1]),np.array([11.,5]),xs]
        def cx():
            t=st.get_value(); i=min(int(t),2); f=t-i
            return path[i]*(1-f)+path[i+1]*f
        def d(): return float(np.linalg.norm(b-A@cx()))
        def col(): return VE if d()<np.linalg.norm(r)+0.05 else RO
        D=always_redraw(lambda: Dot3D(P(A@cx()),color=MO,radius=0.07))
        S=always_redraw(lambda: DashedLine(P(A@cx()),P(b),color=col(),stroke_width=3))
        show([(r"Buscamos el $A\mathbf x$ del plano más cercano a $\mathbf b$",MO,False),(r"distancia $=\|\mathbf b-A\mathbf x\|$",GR,False)])
        num=always_redraw(lambda: VGroup(MathTex(r"\|\mathbf b-A\mathbf x\|=",font_size=32),DecimalNumber(d(),num_decimal_places=2,font_size=32,color=col())).arrange(RIGHT,buff=0.1).to_corner(DR,buff=0.4))
        self.add_fixed_in_frame_mobjects(num)
        self.add(D,S)
        self.play(st.animate.set_value(3),run_time=7,rate_func=linear)
        self.remove(S,D)
        Pd=Dot3D(P(p),color=VE,radius=0.08)
        R=arr(p,b,VE,0.025)
        e1=r/np.linalg.norm(r); e2=a1/np.linalg.norm(a1); h=1.4
        sq=VMobject(stroke_color=BLACK,stroke_width=2).set_points_as_corners([P(p+h*e1),P(p+h*e1+h*e2),P(p+h*e2)])
        LP=lab(r"A\mathbf x^*=(5,13,17)",p,VE,np.array([0,0,-0.45])); LR=lab(r"\mathbf r",(p+b)/2,VE,np.array([0.25,0,0]))
        show([(r"$A\mathbf x^*$ = proyección ortogonal de $\mathbf b$",VE,False),(r"\mathbf r=\mathbf b-A\mathbf x^*=(2,-6,4)\perp\operatorname{Col}(A)",VE,True),(r"A^T\mathbf r=\mathbf 0\iff A^TA\,\mathbf x^*=A^T\mathbf b",BLACK,True),(r"\mathbf x^*=(C,D)=(9,4),\quad \|\mathbf r\|^2=56",BLACK,True)])
        self.play(FadeIn(Pd),Create(R),Create(sq),FadeIn(LP),FadeIn(LR),run_time=1.5)
        self.wait(6)
        self.stop_ambient_camera_rotation()
        self.wait(1)
