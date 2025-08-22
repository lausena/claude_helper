from manimlib import *

class GPTOSS20BCapabilities(Scene):
    CONFIG = {
        "camera_config": {
            "background_color": BLACK,
        }
    }
    
    def construct(self):
        # Title section
        title = Text("OpenAI GPT-OSS-20b", font_size=48, color=WHITE)
        subtitle = Text("Open-Weight Reasoning Model", font_size=24, color=GREY)
        title.to_edge(UP, buff=0.8)
        subtitle.next_to(title, DOWN, buff=0.3)
        
        self.play(Write(title), run_time=1.5)
        self.play(Write(subtitle), run_time=1)
        self.wait(1)
        
        # Model architecture visualization - positioned to avoid title overlap
        center = ORIGIN + DOWN * 0.5
        
        # Central model core
        model_core = Circle(radius=1.0, color=BLUE)
        model_core.set_fill(BLUE, opacity=0.2)
        model_core.move_to(center)
        
        core_text = VGroup(
            Text("GPT-OSS", font_size=18, color=WHITE),
            Text("20B", font_size=22, color=BLUE, weight=BOLD),
            Text("3.6B active", font_size=11, color=GREY)
        )
        core_text.arrange(DOWN, buff=0.08)
        core_text.move_to(model_core.get_center())
        
        self.play(DrawBorderThenFill(model_core), run_time=1)
        self.play(Write(core_text), run_time=1)
        self.wait(0.5)
        
        # Key capabilities as orbiting elements - better positioning
        capabilities = [
            {"name": "Chain-of-Thought\nReasoning", "color": GREEN, "angle": 0},
            {"name": "Tool Use &\nFunction Calling", "color": YELLOW, "angle": TAU/4},
            {"name": "Agentic\nWorkflows", "color": PURPLE, "angle": TAU/2},
            {"name": "Edge Device\nDeployment", "color": ORANGE, "angle": 3*TAU/4}
        ]
        
        capability_objects = []
        connection_lines = []
        
        for cap in capabilities:
            # Create capability circle - smaller to avoid overlaps
            cap_circle = Circle(radius=0.5, color=cap["color"])
            cap_circle.set_fill(cap["color"], opacity=0.3)
            
            # Better positioning with proper spacing
            orbit_radius = 2.8
            position = center + np.array([
                orbit_radius * np.cos(cap["angle"]), 
                orbit_radius * np.sin(cap["angle"]), 
                0
            ])
            cap_circle.move_to(position)
            
            # Create text with better sizing
            cap_text = Text(cap["name"], font_size=12, color=WHITE)
            cap_text.move_to(cap_circle.get_center())
            
            # Calculate proper connection points on circle edges
            direction_to_center = center - position
            direction_unit = direction_to_center / np.linalg.norm(direction_to_center)
            
            # Connection points on actual circle boundaries
            start_point = position + direction_unit * 0.5  # cap_circle radius
            end_point = center + direction_unit * (-1.0)   # model_core radius
            
            connection = Line(start_point, end_point, color=cap["color"], stroke_width=2)
            connection_lines.append(connection)
            
            cap_group = VGroup(cap_circle, cap_text)
            capability_objects.append(cap_group)
        
        # Show capabilities and connections with better timing
        self.play(*[ShowCreation(line) for line in connection_lines], run_time=1.5)
        for cap_obj in capability_objects:
            self.play(FadeIn(cap_obj), run_time=0.6)
        
        self.wait(2)
        
        # Demonstrate reasoning levels - better positioning to avoid overlap
        reasoning_title = Text("Adjustable Reasoning Levels", font_size=22, color=WHITE)
        reasoning_title.move_to(DOWN * 2.8)
        self.play(Write(reasoning_title), run_time=1)
        
        # Create reasoning level indicators with proper spacing
        levels = [
            {"name": "Low", "desc": "Fast responses", "color": RED, "intensity": 0.3},
            {"name": "Medium", "desc": "Balanced speed", "color": YELLOW, "intensity": 0.6},
            {"name": "High", "desc": "Deep analysis", "color": GREEN, "intensity": 1.0}
        ]
        
        level_objects = []
        level_spacing = 2.2  # Better spacing
        start_x = -level_spacing
        
        for i, level in enumerate(levels):
            # Create level indicator
            level_rect = Rectangle(width=1.4, height=0.7, color=level["color"])
            level_rect.set_fill(level["color"], opacity=level["intensity"])
            level_rect.move_to(RIGHT * (start_x + i * level_spacing) + DOWN * 1.8)
            
            level_name = Text(level["name"], font_size=15, color=WHITE, weight=BOLD)
            level_desc = Text(level["desc"], font_size=11, color=WHITE)
            level_text = VGroup(level_name, level_desc)
            level_text.arrange(DOWN, buff=0.08)
            level_text.move_to(level_rect.get_center())
            
            level_group = VGroup(level_rect, level_text)
            level_objects.append(level_group)
        
        self.play(*[FadeIn(level_obj) for level_obj in level_objects], run_time=1.2)
        self.wait(2)
        
        # Clean transition to next section
        fade_out_objects = (
            [reasoning_title] + level_objects + capability_objects + 
            connection_lines + [model_core, core_text]
        )
        self.play(*[FadeOut(obj) for obj in fade_out_objects], run_time=1)
        
        # Show reasoning chain visualization
        chain_title = Text("Chain-of-Thought Process", font_size=32, color=WHITE)
        chain_title.to_edge(UP, buff=0.8)
        
        self.play(
            FadeOut(title),
            FadeOut(subtitle),
            Write(chain_title),
            run_time=1.5
        )
        
        # Create thinking bubbles with proper spacing
        thoughts = [
            "Analyze\ninput",
            "Consider\ncontext", 
            "Apply\nreasoning",
            "Generate\nresponse"
        ]
        
        thought_bubbles = []
        arrows = []
        bubble_spacing = 2.2
        start_x = -3.3
        
        for i, thought in enumerate(thoughts):
            bubble = Circle(radius=0.7, color=BLUE)
            bubble.set_fill(BLUE, opacity=0.2)
            bubble.move_to(RIGHT * (start_x + i * bubble_spacing) + UP * 0.3)
            
            thought_text = Text(thought, font_size=13, color=WHITE)
            thought_text.move_to(bubble.get_center())
            
            bubble_group = VGroup(bubble, thought_text)
            thought_bubbles.append(bubble_group)
        
        # Create arrows between bubbles with proper attachment points
        for i in range(len(thought_bubbles) - 1):
            current_bubble = thought_bubbles[i][0]  # Circle object
            next_bubble = thought_bubbles[i + 1][0]  # Circle object
            
            # Calculate proper connection points
            start_point = current_bubble.get_center() + RIGHT * 0.7
            end_point = next_bubble.get_center() + LEFT * 0.7
            
            arrow = Arrow(start_point, end_point, color=GREEN, stroke_width=2, buff=0)
            arrows.append(arrow)
        
        # Show thinking process with smooth timing
        for i, bubble in enumerate(thought_bubbles):
            self.play(FadeIn(bubble), run_time=0.8)
            if i < len(arrows):
                self.play(ShowCreation(arrows[i]), run_time=0.6)
            self.wait(0.3)
        
        self.wait(2)
        
        # Clean transition to use cases
        all_chain_objects = thought_bubbles + arrows + [chain_title]
        self.play(*[FadeOut(obj) for obj in all_chain_objects], run_time=1)
        
        # Show benefits with detailed explanations
        benefits_title = Text("Why Local GPT-OSS-20b?", font_size=36, color=WHITE)
        benefits_title.to_edge(UP, buff=0.8)
        self.play(Write(benefits_title), run_time=1.2)
        
        # Detailed benefits with explanations
        benefits = [
            {
                "title": "Privacy & Security", 
                "desc": ["No data leaves your machine.", "Great for sensitive research,", "company data, or proprietary text."], 
                "color": GREEN
            },
            {
                "title": "Cost Control", 
                "desc": ["Once downloaded, inference is 'free'", "(aside from electricity/hardware).", "No API usage fees for millions", "of documents."], 
                "color": BLUE
            },
            {
                "title": "Full Control", 
                "desc": ["You decide: fine-tuning,", "quantization, context window,", "batching, prompt engineering", "without API changes."], 
                "color": PURPLE
            },
            {
                "title": "Customization", 
                "desc": ["Fine-tune or LoRA-adapt for", "your exact use case.", "Full visibility into weights,", "tokenizer, and architecture."], 
                "color": ORANGE
            },
            {
                "title": "Offline Availability", 
                "desc": ["Works without internet.", "Useful for travel, secure", "environments, or offline apps."], 
                "color": RED
            }
        ]
        
        benefit_objects = []
        
        # Create scrolling benefits display
        for i, benefit in enumerate(benefits):
            # Create benefit card
            card = Rectangle(width=6, height=3, color=benefit["color"], stroke_width=2)
            card.set_fill(benefit["color"], opacity=0.1)
            card.move_to(DOWN * 0.5)
            
            # Title
            title_text = Text(benefit["title"], font_size=20, color=benefit["color"], weight=BOLD)
            title_text.move_to(card.get_top() + DOWN * 0.5)
            
            # Description
            desc_group = VGroup()
            for line in benefit["desc"]:
                desc_line = Text(line, font_size=14, color=WHITE)
                desc_group.add(desc_line)
            
            desc_group.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            desc_group.move_to(card.get_center() + DOWN * 0.3)
            
            benefit_card = VGroup(card, title_text, desc_group)
            benefit_objects.append(benefit_card)
        
        # Show benefits one by one
        for i, benefit_card in enumerate(benefit_objects):
            self.play(FadeIn(benefit_card), run_time=1.2)
            self.wait(2.5)
            if i < len(benefit_objects) - 1:
                self.play(FadeOut(benefit_card), run_time=0.8)
        
        self.wait(2)
        
        # Final message with proper positioning
        final_message = Text(
            "GPT-OSS-20b: Powerful reasoning, open deployment", 
            font_size=22, 
            color=BLUE
        )
        final_message.to_edge(DOWN, buff=0.8)
        self.play(Write(final_message), run_time=1.5)
        
        self.wait(3)
        
        # Clean fade out
        final_objects = [benefits_title, benefit_objects[-1], final_message]
        self.play(*[FadeOut(obj) for obj in final_objects], run_time=1.5)
        self.wait(1)