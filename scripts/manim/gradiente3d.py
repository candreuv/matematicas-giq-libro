from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; GR="#555555"; RO="#c0392b"
f=lambda x,y: 6*np.exp(-(x*x/4+y*y/1.5))
def grad(x,y):
    v=f(x,y); return np.array([-v*x/2, -v*y/0.75])
X0,Y0=2.3,-1.5
# trayectoria de máximo ascenso: dx/dt = grad f / |grad f| (paso fijo)
path=[np.array([X0,Y0])]
while True:
    g=grad(*path[-1]); n=np.linalg.norm(g)
    if n<0.02 or len(path)>2000: break
    path.append(path[-1]+0.01*g/n)
path=np.array(path)
class Gradiente3D(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-3,3,1],y_range=[-3,3,1],z_range=[0,6.5,2],x_length=6,y_length=6,z_length=3.4,
                      axis_config={"color":GR,"stroke_width":1.2,"include_ticks":False},tips=False)
        self.set_camera_orientation(phi=62*DEGREES,theta=25*DEGREES,zoom=0.95)
        ax.shift(DOWN*0.5+RIGHT*0.2)
        surf=Surface(lambda x,y: ax.c2p(x,y,f(x,y)),u_range=[-3,3],v_range=[-3,3],resolution=(30,30),fill_opacity=0.6,stroke_color=WHITE,stroke_width=0.25,checkerboard_colors=False)
        surf.set_fill_by_value(axes=ax,colorscale=[("#2f6fb0",0),("#8fbbe8",3),("#e9f2fb",6)],axis=2)
        xl=MathTex("x",font_size=30,color=GR).move_to(ax.c2p(3.4,0,0)); yl=MathTex("y",font_size=30,color=GR).move_to(ax.c2p(0,3.4,0))
        self.add(ax); self.add_fixed_orientation_mobjects(xl,yl)
        tit=MathTex(r"f(x,y)=6\,e^{-x^2/4-y^2/1.5}",font_size=32,color=AZ).to_corner(UL,buff=0.3)
        self.add_fixed_in_frame_mobjects(tit)
        self.play(FadeIn(surf),run_time=1.2)
        P3=ax.c2p(X0,Y0,f(X0,Y0)); P0=ax.c2p(X0,Y0,0)
        self.play(FadeIn(Dot3D(P3,color=BLACK,radius=0.08)),FadeIn(Dot3D(P0,color=BLACK,radius=0.06)),Create(DashedLine(P0,P3,color=GR,stroke_width=1.5)),run_time=0.6)
        g=grad(X0,Y0); gn=np.linalg.norm(g)
        # abanico de direcciones tangentes a la superficie en P
        fan=VGroup()
        for k in range(16):
            t=k*TAU/16; u=np.array([np.cos(t),np.sin(t)]); d=g@u; a=0.9
            fan.add(Line(P3,ax.c2p(X0+a*u[0],Y0+a*u[1],f(X0,Y0)+a*d),color=GR,stroke_width=2.5,stroke_opacity=0.8))
        cap1=VGroup(Tex(r"Desde $P$ se puede salir en cualquier dirección $\mathbf u$;",font_size=25),
                    Tex(r"cada una tiene su pendiente $D_{\mathbf u}f(P)=\nabla f\cdot\mathbf u$.",font_size=25)).arrange(DOWN,aligned_edge=LEFT,buff=0.06).to_corner(DL,buff=0.3)
        self.add_fixed_in_frame_mobjects(cap1)
        self.play(LaggedStart(*[Create(l) for l in fan],lag_ratio=0.08),FadeIn(cap1),run_time=2)
        ug=g/gn; a=1.1
        Gb=Arrow3D(P0,ax.c2p(X0+a*ug[0],Y0+a*ug[1],0),color=RO,thickness=0.025,height=0.22,base_radius=0.08)
        Gs=Line(P3,ax.c2p(X0+a*ug[0],Y0+a*ug[1],f(X0,Y0)+a*gn),color=RO,stroke_width=7)
        gl=MathTex(r"\nabla f(P)",font_size=30,color=RO).move_to(ax.c2p(X0+1.5*ug[0],Y0+1.5*ug[1],0.2)); self.add_fixed_orientation_mobjects(gl)
        cap2=VGroup(Tex(r"La más empinada es la del gradiente:",font_size=25,color=RO),
                    MathTex(r"\nabla f(P)=(%.2f,\ %.2f),\quad \text{pendiente máxima}=\|\nabla f(P)\|=%.2f"%(g[0],g[1],gn),font_size=26,color=RO)).arrange(DOWN,aligned_edge=LEFT,buff=0.08).to_corner(DL,buff=0.3)
        self.play(FadeOut(cap1),run_time=0.3)
        self.add_fixed_in_frame_mobjects(cap2)
        self.play(Create(Gb),Create(Gs),FadeIn(gl),FadeIn(cap2),run_time=1.2)
        self.begin_ambient_camera_rotation(rate=0.04)
        self.wait(2)
        self.play(FadeOut(fan),FadeOut(cap2),FadeOut(gl),run_time=0.6)
        # subida siguiendo el gradiente
        s=ValueTracker(0); N=len(path)-1
        cur=lambda: path[min(int(s.get_value()*N),N)]
        trail3=always_redraw(lambda: VMobject(color=RO,stroke_width=4).set_points_as_corners([ax.c2p(p[0],p[1],f(*p)) for p in path[:max(int(s.get_value()*N),1)+1:5]] if int(s.get_value()*N)>5 else [P3,P3+1e-4*RIGHT]))
        trail0=always_redraw(lambda: VMobject(color=RO,stroke_width=2.5,stroke_opacity=0.7).set_points_as_corners([ax.c2p(p[0],p[1],0) for p in path[:max(int(s.get_value()*N),1)+1:5]] if int(s.get_value()*N)>5 else [P0,P0+1e-4*RIGHT]))
        def bola(): p=cur(); return Dot3D(ax.c2p(p[0],p[1],f(*p)),color=NA,radius=0.1)
        def flecha():
            p=cur(); gg=grad(*p); n=np.linalg.norm(gg); L=0.45*n
            if L<0.05: return VGroup()
            return Arrow3D(ax.c2p(p[0],p[1],0),ax.c2p(p[0]+L*gg[0]/n,p[1]+L*gg[1]/n,0),color=RO,thickness=0.02,height=0.18,base_radius=0.06)
        B=always_redraw(bola); F=always_redraw(flecha)
        self.remove(Gb,Gs)
        def panel():
            p=cur(); n=np.linalg.norm(grad(*p))
            return VGroup(Tex(r"Siguiendo siempre $\nabla f$ se sube por el camino más empinado",font_size=25,color=RO),
                          MathTex(r"\|\nabla f\|=%.2f"%n,font_size=30,color=RO)).arrange(DOWN,aligned_edge=LEFT,buff=0.08).to_corner(DL,buff=0.3)
        pan=panel()
        def upd(m): m.become(panel()); self.add_fixed_in_frame_mobjects(m)
        pan.add_updater(upd); self.add_fixed_in_frame_mobjects(pan)
        self.add(trail3,trail0,B,F)
        self.play(s.animate.set_value(1),run_time=7,rate_func=rate_functions.ease_in_out_sine)
        pan.clear_updaters()
        fin=VGroup(Tex(r"En la cima el gradiente se anula: $\nabla f=\mathbf 0$.",font_size=25,color=VE),
                   Tex(r"El agua baja por el mismo camino, en la dirección de $-\nabla f$.",font_size=25,color=VE)).arrange(DOWN,aligned_edge=LEFT,buff=0.06).next_to(pan,UP,aligned_edge=LEFT,buff=0.15)
        self.add_fixed_in_frame_mobjects(fin); self.play(FadeIn(fin),run_time=0.8)
        self.wait(3)
