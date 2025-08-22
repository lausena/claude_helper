from manimlib import *

class ArxivPeerReviewer(Scene):
    CONFIG = {
        "camera_config": {
            "background_color": BLACK,
        }
    }
    
    def construct(self):
        # Title
        title = Text("AI Peer Reviewer", font_size=42, color=WHITE)
        subtitle = Text("Testing GPT-OSS-20b with Claude Code", font_size=24, color=BLUE)
        
        title.to_edge(UP, buff=0.8)
        subtitle.next_to(title, DOWN, buff=0.3)
        
        self.play(Write(title), run_time=1.5)
        self.play(Write(subtitle), run_time=1)
        self.wait(1)
        
        # Simple workflow: Paper → Model → Review
        # arXiv Paper
        paper = Rectangle(width=1.8, height=2.4, color=ORANGE, stroke_width=3)
        paper.set_fill(ORANGE, opacity=0.1)
        paper.move_to(LEFT * 4 + DOWN * 0.5)
        
        paper_text = VGroup(
            Text("arXiv", font_size=14, color=ORANGE, weight=BOLD),
            Text("Research", font_size=12, color=WHITE),
            Text("Paper", font_size=12, color=WHITE)
        )
        paper_text.arrange(DOWN, buff=0.1)
        paper_text.move_to(paper.get_center())
        
        paper_group = VGroup(paper, paper_text)
        
        # GPT-OSS Model
        model = Circle(radius=1.2, color=BLUE, stroke_width=3)
        model.set_fill(BLUE, opacity=0.2)
        model.move_to(ORIGIN + DOWN * 0.5)
        
        model_text = VGroup(
            Text("GPT-OSS-20b", font_size=16, color=WHITE),
            Text("Local Model", font_size=10, color=WHITE)
        )
        model_text.arrange(DOWN, buff=0.05)
        model_text.move_to(model.get_center())
        
        model_group = VGroup(model, model_text)
        
        # Review Output
        review = Rectangle(width=2.4, height=3.2, color=GREEN, stroke_width=3)
        review.set_fill(GREEN, opacity=0.1)
        review.move_to(RIGHT * 4 + DOWN * 0.5)
        
        review_text = VGroup(
            Text("Peer", font_size=14, color=GREEN, weight=BOLD),
            Text("Reviewed", font_size=14, color=GREEN, weight=BOLD),
            Text("LaTeX Report", font_size=12, color=WHITE)
        )
        review_text.arrange(DOWN, buff=0.1)
        review_text.move_to(review.get_center())
        
        review_group = VGroup(review, review_text)
        
        # Show components
        self.play(FadeIn(paper_group), run_time=1.2)
        self.wait(0.5)
        self.play(FadeIn(model_group), run_time=1.2)
        self.wait(0.5)
        self.play(FadeIn(review_group), run_time=1.2)
        self.wait(1)
        
        # Add connecting arrows with proper attachment points and smooth animation
        arrow1_start = paper.get_right()
        arrow1_end = model.get_left()
        arrow1 = Arrow(arrow1_start, arrow1_end, color=WHITE, stroke_width=2, buff=0.1)
        
        arrow2_start = model.get_right()
        arrow2_end = review.get_left()
        arrow2 = Arrow(arrow2_start, arrow2_end, color=WHITE, stroke_width=2, buff=0.1)
        
        # Use GrowFromPoint for smoother arrow animation
        self.play(GrowFromPoint(arrow1, arrow1_start), run_time=0.8)
        self.play(GrowFromPoint(arrow2, arrow2_start), run_time=0.8)
        self.wait(1)
        
        # Demonstrate the process
        process_title = Text("Review Process", font_size=28, color=WHITE)
        process_title.move_to(UP * 2.5)
        
        self.play(
            FadeOut(VGroup(title, subtitle)),
            Write(process_title),
            run_time=1
        )
        
        # Show analysis steps appearing above the model
        steps = [
            "Reading paper...",
            "Analyzing methodology...", 
            "Checking citations...",
            "Evaluating results..."
        ]
        
        step_text = Text("", font_size=14, color=YELLOW)
        step_text.move_to(model.get_center() + UP * 2)
        
        for step in steps:
            step_text.become(Text(step, font_size=14, color=YELLOW))
            self.play(Write(step_text), run_time=1)
            self.wait(0.8)
            self.play(FadeOut(step_text), run_time=0.45)
        
        # Show final review content
        final_review = VGroup(
            Text("REVIEW COMPLETE", font_size=12, color=GREEN, weight=BOLD),
            Text("", font_size=2),  # spacer
            Text("✓ Strong methodology", font_size=10, color=WHITE),
            Text("✓ Clear results", font_size=10, color=WHITE),
            Text("⚠ Minor revisions needed", font_size=10, color=YELLOW),
            Text("", font_size=2),  # spacer
            Text("Recommendation: ACCEPT", font_size=11, color=GREEN, weight=BOLD)
        )
        final_review.arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        final_review.move_to(review.get_center())
        
        # Replace review text with actual content
        self.play(
            FadeOut(review_text),
            Write(final_review),
            run_time=2
        )
        self.wait(1)
        
        # Key benefits - detailed explanations
        benefits_title = Text("Why Local GPT-OSS-20b?", font_size=24, color=WHITE)
        benefits_title.to_edge(UP, buff=0.8)
        
        # Detailed benefits with explanations
        benefits = [
            {
                "title": "Privacy & Security", 
                "desc": ["No data leaves your machine. Great if you're working with sensitive research papers, company data, or proprietary text."], 
                "color": GREEN
            },
            {
                "title": "Cost Control", 
                "desc": ["Once downloaded, inference is 'free' (aside from electricity and hardware wear). No API usage fees, which adds up if you're processing millions of documents."], 
                "color": BLUE
            },
            {
                "title": "Full Control", 
                "desc": ["You decide how the model runs: fine-tuning, quantization, context window size, batching, etc. Can experiment with prompt engineering without worrying about API changes."], 
                "color": PURPLE
            },
            {
                "title": "Customization", 
                "desc": ["You can fine-tune or LoRA-adapt the model for your exact use case (e.g., peer reviewing academic papers, classification). Full visibility into weights, tokenizer, and architecture."], 
                "color": ORANGE
            },
            {
                "title": "Offline Availability", 
                "desc": ["Works without an internet connection, which is useful for travel, secure environments, or offline apps."], 
                "color": RED
            }
        ]
        
        # Clear everything before benefits section
        self.play(
            *[FadeOut(obj) for obj in [paper_group, model_group, review, arrow1, arrow2, process_title, final_review]],
            run_time=1.5
        )
        
        # Now show benefits title
        self.play(Write(benefits_title), run_time=1)
        
        # Show benefits as bullet points with proper formatting
        all_benefits = VGroup()
        
        for benefit in benefits:
            # Main bullet point (title) - smaller font
            title_bullet = Text(f"• {benefit['title']}", font_size=14, color=benefit["color"], weight=BOLD)
            
            # Description lines (no dashes, just indented continuation) - smaller font
            desc_lines = VGroup()
            for line in benefit["desc"]:
                desc_line = Text(f"  {line}", font_size=11, color=WHITE)
                desc_lines.add(desc_line)
            
            desc_lines.arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            
            # Combine title and description
            benefit_group = VGroup(title_bullet, desc_lines)
            benefit_group.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            
            all_benefits.add(benefit_group)
        
        all_benefits.arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        all_benefits.move_to(DOWN * 0.2)
        
        # Show all benefits at once
        self.play(Write(all_benefits), run_time=3)
        self.wait(4)
        
        self.wait(3)
        
        # Clean ending
        self.play(
            FadeOut(VGroup(benefits_title, all_benefits)),
            run_time=1.5
        )
        self.wait(1)
