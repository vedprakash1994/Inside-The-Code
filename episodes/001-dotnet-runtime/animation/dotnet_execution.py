from manim import *

class DotNetExecution(Scene):
    def construct(self):
        title = Text("Inside The .NET Runtime", color=BLUE).to_edge(UP)
        self.play(Write(title))

        labels = ["C# Source", "Roslyn", "IL + Metadata", "Runtime / JIT"]
        colors = [BLUE, YELLOW, GREEN, PURPLE]
        boxes = VGroup()
        texts = VGroup()

        for label, color in zip(labels, colors):
            box = RoundedRectangle(
                corner_radius=0.12, width=2.7, height=1.1,
                color=color
            )
            text = Text(label, font_size=24).move_to(box)
            boxes.add(box)
            texts.add(text)

        boxes.arrange(RIGHT, buff=0.28).move_to(ORIGIN)
        for i, text in enumerate(texts):
            text.move_to(boxes[i].get_center())

        for box, text in zip(boxes, texts):
            self.play(Create(box), FadeIn(text))

        arrows = VGroup(*[
            Arrow(boxes[i].get_right(), boxes[i+1].get_left(), buff=0.08)
            for i in range(len(boxes)-1)
        ])
        for arrow in arrows:
            self.play(GrowArrow(arrow))

        note = Text(
            "Conceptual overview — execution paths can vary",
            font_size=20, color=GRAY
        ).to_edge(DOWN)
        self.play(FadeIn(note))
        self.wait(3)
