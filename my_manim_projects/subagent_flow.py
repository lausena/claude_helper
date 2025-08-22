from manimlib import *

class SubagentFlow(Scene):
    CONFIG = {
        "camera_config": {
            "background_color": None,  # Transparent background
        }
    }
    
    def construct(self):
        # Title
        title = Text("Claude Code Subagents", font_size=48, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait()

        # Agentic SDLC Flow

        # Create SDLC agents in vertical sequence
        sdlc_agents = []
        sdlc_labels = ["Product\nManager", "Software\nArchitect", "Stakeholder\nReview"]
        sdlc_colors = [PURPLE, ORANGE, RED]
        
        for i, (label, color) in enumerate(zip(sdlc_labels, sdlc_colors)):
            # Position agents vertically on the right side
            y_position = 1.5 - (i * 2.0)  # Spread vertically
            
            # Create agent circle
            agent = Circle(radius=0.6, color=color)
            agent.set_fill(color, opacity=0.3)
            agent.move_to(RIGHT * 4 + UP * y_position)
            
            # Create label
            label_text = Text(label, font_size=14, color=WHITE)
            label_text.move_to(agent.get_center())
            
            agent_group = VGroup(agent, label_text)
            sdlc_agents.append(agent_group)
        
        # Show SDLC agents
        self.play(*[FadeIn(agent) for agent in sdlc_agents])
        self.wait()
        
        # Create arrows between SDLC agents
        sdlc_arrows = []
        for i in range(len(sdlc_agents) - 1):
            arrow = Arrow(
                sdlc_agents[i][0].get_center() + DOWN * 0.5,
                sdlc_agents[i + 1][0].get_center() + UP * 0.5,
                color=GREEN,
                stroke_width=0.5
            )
            sdlc_arrows.append(arrow)
        
        self.play(*[ShowCreation(arrow) for arrow in sdlc_arrows])
        self.wait()
        
        # Sequential workflow simulation
        workflow_labels = ["Define Specs", "Design System", "Review Alignment"]
        workflow_results = ["✓ Requirements Set", "✓ Architecture Ready", "✓ Design Approved"]
        
        for i, (agent, work_label, result_label) in enumerate(zip(sdlc_agents, workflow_labels, workflow_results)):
            # Highlight current agent working
            self.play(
                agent[0].animate.scale(1.2).set_fill(opacity=0.6),
                run_time=0.5
            )
            
            # Show work label
            work_text = Text(work_label, font_size=12, color=WHITE)
            work_text.move_to(agent[0].get_center() + RIGHT * 1.5)
            self.play(FadeIn(work_text))
            self.wait(1)
            
            # Show completion
            result_text = Text(result_label, font_size=12, color=GREEN)
            result_text.move_to(work_text.get_center())
            self.play(
                FadeOut(work_text),
                FadeIn(result_text),
                agent[0].animate.scale(1/1.2).set_fill(opacity=0.3)
            )
            self.wait(0.5)
            
            # If not the last agent, show handoff
            if i < len(sdlc_agents) - 1:
                # Create handoff packet
                handoff_packet = Dot(radius=0.12, color=WHITE)
                handoff_packet.move_to(agent[0].get_center())
                
                self.play(
                    handoff_packet.animate.move_to(sdlc_agents[i + 1][0].get_center()),
                    run_time=1
                )
                self.play(FadeOut(handoff_packet))
            
            self.wait(0.5)
        
        # Final completion message
        # completion_text = Text("SDLC Planning Complete!", font_size=20, color=GREEN)
        # completion_text.move_to(RIGHT * 4 + DOWN * 2.5)
        # self.play(Write(completion_text))

        self.wait(2)
        # End Agentic SDLC Flow


        # Create main Claude agent (central circle) - positioned lower and to the left
        main_agent = Circle(radius=1.0, color=WHITE)
        main_agent.set_fill(WHITE, opacity=0.3)
        main_agent.shift(DOWN * 0.5 + LEFT * 3)  # Move down and left to make room
        main_label = Text("Claude\nCode", font_size=20, color=BLACK)
        main_label.move_to(main_agent.get_center())
        main_group = VGroup(main_agent, main_label)
        
        # Create subagents (smaller circles around main agent)
        subagents = []
        subagent_labels = [
            "Backend\nEngineer", 
            "Frontend\nEngineer",
            "Quality\nReviewer",
            "Deployment\nSpecialist"
        ]
        subagent_color = BLUE  # Single color for all subagents
        
        # Position subagents in a circle around main agent, avoiding top overlap
        for i, label in enumerate(subagent_labels):
            # Start from bottom and go clockwise, skipping the top position
            angle = (i * TAU / 4) + (TAU / 8)  # Offset to avoid top position
            radius = 2.8
            
            # Create subagent circle
            subagent = Circle(radius=0.6, color=subagent_color)
            subagent.set_fill(subagent_color, opacity=0.3)
            # Position relative to main agent's center
            position = main_agent.get_center() + [radius * np.cos(angle), radius * np.sin(angle), 0]
            subagent.move_to(position)
            
            # Create label
            label_text = Text(label, font_size=14, color=WHITE)
            label_text.move_to(subagent.get_center())
            
            subagent_group = VGroup(subagent, label_text)
            subagents.append(subagent_group)

        # Show main agent first
        self.play(FadeIn(main_group))
        self.wait()

        # Show subagents appearing
        self.play(*[FadeIn(subagent) for subagent in subagents])
        self.wait()

        # Show connections between main agent and subagents
        connections = []
        for subagent in subagents:
            # Calculate connection points on the circumference of both circles
            main_center = main_agent.get_center()
            subagent_center = subagent[0].get_center()
            
            # Direction vector from main to subagent
            direction = subagent_center - main_center
            direction_unit = direction / np.linalg.norm(direction)
            
            # Connection points on circumference (using known radius values)
            main_radius = 1.0  # Main agent radius from line 109
            subagent_radius = 0.6  # Subagent radius from line 133
            main_connection_point = main_center + direction_unit * main_radius
            subagent_connection_point = subagent_center - direction_unit * subagent_radius
            
            line = Line(main_connection_point, subagent_connection_point)
            line.set_stroke(WHITE, width=3, opacity=0.6)
            connections.append(line)
        
        self.play(*[ShowCreation(line) for line in connections])
        self.wait()

        # Simulate task delegation
        task_text = Text("Task: Implement a new feature X.", font_size=20, color=WHITE)
        task_text.to_edge(DOWN + 0.5)
        self.play(Write(task_text))
        
        # Show tasks being sent to subagents
        tasks = []
        task_labels = ["Building BE", "Building FE", "Reviewing Quality", "Setting Up Deploy"]
        
        for i, (subagent, task_label) in enumerate(zip(subagents, task_labels)):
            # Create task packet as a small circle/dot
            task_packet = Dot(radius=0.15, color=WHITE)
            task_packet.set_fill(WHITE, opacity=0.9)
            task_packet.move_to(main_agent.get_center())
            
            # Animate task moving to subagent
            self.play(
                task_packet.animate.move_to(subagent[0].get_center()),
                run_time=0.8
            )
            
            # Replace with task label
            task_label_obj = Text(task_label, font_size=12, color=WHITE)
            task_label_obj.move_to(subagent[0].get_center() + DOWN * 0.75)
            self.play(
                FadeOut(task_packet),
                FadeIn(task_label_obj)
            )
            tasks.append(task_label_obj)
        
        self.wait(2)

        # Show subagents working (pulsing effect)
        self.play(*[
            subagent[0].animate.scale(1.2).set_fill(opacity=0.6)
            for subagent in subagents
        ], run_time=0.5)
        self.play(*[
            subagent[0].animate.scale(1/1.2).set_fill(opacity=0.3)
            for subagent in subagents
        ], run_time=0.5)
        
        # Repeat pulsing
        for _ in range(2):
            self.play(*[
                subagent[0].animate.scale(1.1).set_fill(opacity=0.5)
                for subagent in subagents
            ], run_time=0.3)
            self.play(*[
                subagent[0].animate.scale(1/1.1).set_fill(opacity=0.3)
                for subagent in subagents
            ], run_time=0.3)

        # Show results flowing back
        results = []
        result_labels = ["✓ Backend Implemented", "✓ UI/UX Implemented", "✓ Code OK", "✓ Deployment Complete"]
        
        for i, (subagent, result_label) in enumerate(zip(subagents, result_labels)):
            # Create result packet as a small triangle pointing toward center
            result_packet = Dot(radius=0.15, color=WHITE)
            result_packet.set_fill(subagent_color, opacity=0.8)
            result_packet.scale(0.2)
            result_packet.move_to(subagent[0].get_center())
            
            # Animate result moving back to main agent
            self.play(
                result_packet.animate.move_to(main_agent.get_center()),
                run_time=0.8
            )
            
            # Show result label briefly
            result_label_obj = Text(result_label, font_size=12, color=subagent_color)
            result_label_obj.move_to(main_agent.get_center() + DOWN * (0.5 + i * 0.3))
            self.play(
                FadeOut(result_packet),
                FadeIn(result_label_obj)
            )
            results.append(result_label_obj)
        
        self.wait(2)

        # Final message
        final_text = Text("Tasks completed!", font_size=24, color=subagent_color)
        final_text.move_to(task_text.get_center())
        self.play(
            FadeOut(task_text),
            FadeIn(final_text)
        )
        
        self.wait(3)

        # Clean up for next iteration or end
        self.play(
            *[FadeOut(obj) for obj in tasks + results],
            FadeOut(final_text)
        )
        self.wait()
        
        # Add sequential SDLC planning flow on the right side
        # planning_title = Text("Sequential Planning Flow", font_size=24, color=WHITE)
        # planning_title.move_to(RIGHT * 4 + UP * 2.5)
        # self.play(Write(planning_title))
        # self.wait()
        
      


# class SubagentFlowInteractive(Scene):
#     def construct(self):
#         # Start with the basic scene
#         subagent_scene = SubagentFlow()
        
#         # Add interactive elements
#         instruction_text = Text(
#             "Press 'q' to exit, or explore the visualization",
#             font_size=16,
#             color=WHITE
#         )
#         instruction_text.to_corner(DL)
#         self.add(instruction_text)
        
#         # Run the main visualization
#         subagent_scene.construct()
        
#         # Enable interaction
#         self.embed()