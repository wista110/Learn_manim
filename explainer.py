# file: explainer.py
from manim import *

# 画面設定（白背景・フルHD）
config.background_color = WHITE
config.frame_width = 14
config.pixel_width = 1920
config.pixel_height = 1080

class SimpleExplainer(Scene):
    def construct(self):
        # 1) タイトル
        title = Text("なぜ勾配は重要？", color=BLACK, weight=BOLD).scale(0.9).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        # 2) 箇条書き（左寄せ＋簡潔）
        bullets = VGroup(
            Text("・変化の大きさを数で表せる", color=BLACK),
            Text("・最適化で最も使われる指標", color=BLACK),
            Text("・グラフで直感的に理解できる", color=BLACK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(LEFT).shift(DOWN*0.5)

        for b in bullets:
            self.play(FadeIn(b, shift=RIGHT*0.3), run_time=0.35)
        self.wait(0.3)

        # 3) 数式の導入→変形（TextでLaTeX不要に）
        eq1 = Text("f(x) = x²", color=BLACK).scale(1).to_edge(RIGHT).shift(UP*1.2)
        eq2 = Text("f'(x) = 2x", color=BLACK).scale(1).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1), run_time=0.6)
        self.play(Write(eq2), run_time=0.8)
        self.wait(0.2)

        # 4) 座標軸と関数グラフ
        ax = Axes(
            x_range=[-3, 3, 1], y_range=[-1, 9, 1],
            x_length=6, y_length=4,
            axis_config={"color": GREY_B},
            tips=False,
        ).to_edge(DOWN).shift(RIGHT*1.0)

        graph = ax.plot(lambda x: x**2, color=BLACK, stroke_width=6)
        label = ax.get_graph_label(graph, label=Text("y = x²", color=BLACK).scale(0.7))
        self.play(Create(ax), run_time=0.7)
        self.play(Create(graph), FadeIn(label, shift=UP*0.2), run_time=0.8)

        # 5) 接線と勾配の可視化（点を動かす）
        x0 = 1.2
        dot = Dot(ax.coords_to_point(x0, x0**2), color=BLUE, radius=0.06)
        def get_tangent():
            slope = 2 * x0  # f'(x) = 2x
            point = ax.coords_to_point(x0, x0**2)
            dx = 1.5
            start_point = ax.coords_to_point(x0 - dx, x0**2 - slope * dx)
            end_point = ax.coords_to_point(x0 + dx, x0**2 + slope * dx)
            return Line(start_point, end_point, color=BLUE)
        
        tangent = always_redraw(get_tangent)
        slope_text = always_redraw(lambda:
            Text(f"f'(x) = 2x = {2*x0:.1f}", color=BLUE).scale(0.8).next_to(ax, UP)
        )

        self.play(FadeIn(dot), Create(tangent), FadeIn(slope_text), run_time=0.8)

        # 点を左右にアニメーションして勾配が変わる様子を見せる
        def move_x(new_x, t=1.2):
            nonlocal x0
            x0 = new_x
            self.play(dot.animate.move_to(ax.coords_to_point(x0, x0**2)), run_time=t)

        move_x(-1.5, 1.0)
        move_x(0.0, 0.8)
        move_x(2.0, 1.0)

        # 6) 軽い待機（カメラズーム省略）
        self.wait(1.0)

        # 7) まとめテキスト
        summary = Text("勾配 = 変化の向きと大きさ", color=BLACK, weight=BOLD).scale(0.9).to_edge(DOWN)
        self.play(Write(summary), run_time=0.6)
        self.wait(0.8)
