from manim import *


class HelloScene(Scene):
    def construct(self):
        text = Text("Hello, Manim Bot!", font_size=72)
        self.play(Write(text))
        self.wait()
