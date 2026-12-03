from manim import *
import numpy as np
config.background_color = WHITE
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; GR="#555555"; RO="#c0392b"
f=lambda x,y: 8-x*x-y*y/2
X0,Y0=1.0,-1.0; Z0=f(X0,Y0)            # 6.5
L=lambda x,y: Z0-2*(x-X0)+(y-Y0)      # plano tangente
W0=1.4
class PlanoTangente(ThreeDScene):
    def construct(self):
        MathTex.set_default(color=BLACK); Tex.set_default(color=BLACK)
        ax=ThreeDAxes(x_range=[-3,3,1],y_range=[-3,3,1],z_range=[0,9,3],x_length=6,y_length=6,z_length=4.5,
                      axis_config={"color":GR,"stroke_width":1.2,"include_ticks":False},tips=False)
        self.set_camera_orientation(phi=64*DEGREES,theta=-50*DEGREES,zoom=0.95,frame_center=ax.c2p(0,0,4))
        cs=[("#173f73",1.5),("#2f6fb0",5),("#8fbbe8",8)]
        cupula=Surface(lambda r,t: ax.c2p(r*np.cos(t),r*np.sin(t),f(r*np.cos(t),r*np.sin(t))),u_range=[0,2.5],v_range=[0,TAU],resolution=(16,40),
                       fill_opacity=0.9,stroke_color=WHITE,stroke_width=0.3,checkerboard_colors=False)
        cupula.set_fill_by_value(axes=ax,colorscale=cs,axis=2)
        self.add(ax)
        t1=MathTex(r"z=f(x,y)=8-x^2-\tfrac{y^2}{2}",font_size=32,color=AZ)
        t2=MathTex(r"z=L(x,y)=6.5-2(x-1)+(y+1)",font_size=32,color=NA)
        t3=Tex(r"plano tangente en $P=(1,-1,6.5)$",font_size=28,color=NA)
        cab=VGroup(t1,t2,t3).arrange(DOWN,aligned_edge=LEFT,buff=0.12).to_corner(UL,buff=0.3)
        self.add_fixed_in_frame_mobjects(cab); cab.set_opacity(0)
        self.play(FadeIn(cupula),cab[0].animate.set_opacity(1),run_time=1.3)
        w=ValueTracker(W0)
        def plano():
            ww=w.get_value()
            return Surface(lambda x,y: ax.c2p(x,y,L(x,y)),u_range=[X0-ww,X0+ww],v_range=[Y0-ww,Y0+ww],resolution=(8,8),
                           fill_opacity=0.0,checkerboard_colors=False,stroke_color=NA,stroke_width=2.2)
        PL=always_redraw(plano)
        P=always_redraw(lambda: Dot3D(ax.c2p(X0,Y0,Z0),color=BLACK,radius=0.07*w.get_value()/W0))
        self.play(FadeIn(P),run_time=0.4)
        self.play(Create(plano()),cab[1].animate.set_opacity(1),cab[2].animate.set_opacity(1),run_time=1.2)
        self.remove(*[m for m in self.mobjects if isinstance(m,Surface) and m is not cupula]); self.add(PL)
        self.wait(1)
        # trozo de superficie alrededor de P, re-mallado en cada fotograma para que siga siendo liso al ampliar
        def trozo():
            ww=w.get_value()
            s=Surface(lambda x,y: ax.c2p(x,y,f(x,y)),u_range=[X0-ww,X0+ww],v_range=[Y0-ww,Y0+ww],resolution=(16,16),
                      fill_opacity=0.95,stroke_color=WHITE,stroke_width=0.3,checkerboard_colors=False)
            s.set_fill_by_value(axes=ax,colorscale=[("#1d4f8f",Z0-2.5*ww),("#2f6fb0",Z0),("#8fbbe8",Z0+2.5*ww)],axis=2)
            return s
        TR=always_redraw(trozo)
        def gaps():
            ww=w.get_value(); g=VGroup()
            for u,v in [(1,1),(1,-1),(-1,1),(-1,-1),(1,0),(0,1),(-1,0),(0,-1)]:
                x,y=X0+u*ww,Y0+v*ww
                g.add(Line(ax.c2p(x,y,L(x,y)),ax.c2p(x,y,f(x,y)),color=RO,stroke_width=5))
            return g
        G=always_redraw(gaps)
        self.play(FadeOut(cupula),FadeIn(TR),FadeOut(ax),run_time=1.0)
        self.add(G)
        def panel():
            ww=w.get_value()
            return VGroup(MathTex(r"\text{ventana: }|x-1|,\ |y+1|\le %.3f"%ww,font_size=28),
                          MathTex(r"\text{separación máxima }|f-L| = %.4f"%(1.5*ww*ww),font_size=28,color=RO),
                          MathTex(r"\frac{\text{separación}}{\text{distancia a }P}\approx %.3f"%(1.5*ww/np.sqrt(2)),font_size=28,color=RO)
                          ).arrange(DOWN,aligned_edge=LEFT,buff=0.14).to_corner(DL,buff=0.3)
        pan=panel()
        def upd(m): m.become(panel()); self.add_fixed_in_frame_mobjects(m)
        pan.add_updater(upd); self.add_fixed_in_frame_mobjects(pan)
        zl=VGroup(Tex(r"zoom",font_size=28),MathTex(r"\times 1",font_size=30)).arrange(RIGHT,buff=0.15).to_corner(UR,buff=0.35)
        def updz(m):
            m.become(VGroup(Tex(r"zoom",font_size=28),MathTex(r"\times %d"%round(W0/w.get_value()),font_size=30)).arrange(RIGHT,buff=0.15).to_corner(UR,buff=0.35)); self.add_fixed_in_frame_mobjects(m)
        zl.add_updater(updz); self.add_fixed_in_frame_mobjects(zl)
        # cámara: centrada en P y con zoom inversamente proporcional a la ventana
        Zc=1.05
        self.move_camera(frame_center=ax.c2p(X0,Y0,Z0),zoom=Zc,run_time=1.5)
        cam=Mobject()
        cam.add_updater(lambda m: self.camera.zoom_tracker.set_value(Zc*W0/w.get_value()))
        self.add(cam)
        self.begin_ambient_camera_rotation(rate=0.03)
        self.play(w.animate.set_value(0.015),run_time=9,rate_func=rate_functions.ease_in_out_sine)
        pan.clear_updaters(); zl.clear_updaters()
        lim=MathTex(r"\lim_{(x,y)\to(1,-1)}\frac{f(x,y)-L(x,y)}{\|(x,y)-(1,-1)\|}=0",font_size=32,color=VE)
        txt=Tex(r"Al ampliar, la superficie se confunde con su plano tangente:",font_size=26,color=VE)
        fin=VGroup(txt,lim).arrange(DOWN,aligned_edge=RIGHT,buff=0.1).to_corner(DR,buff=0.3)
        self.add_fixed_in_frame_mobjects(fin); self.play(FadeIn(fin),run_time=0.8)
        self.wait(3)
