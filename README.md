# Claude Helper Research Project

## Manim Visualizations

This project contains manim visualizations for understanding Claude Code concepts.

### Subagent Flow Visualization

Located in `my_manim_projects/subagent_flow.py` - demonstrates how subagents work in Claude Code with parallel task delegation.

## Manim Export Commands

### Basic Video Export

```bash
cd my_manim_projects

# Export as MP4 video (most common)
manimgl subagent_flow.py SubagentFlow -o

manimgl subagent_flow.py SubagentFlow --transparent -o


```s

### Export Options

**High quality video:**
```bash
# Export in high quality (1440p)
manimgl subagent_flow.py SubagentFlow -o --resolution 1440p60

# Export in 4K
manimgl subagent_flow.py SubagentFlow -o --resolution 2160p60
```

**Different formats:**
```bash
# Export as GIF (smaller file, good for web)
manimgl subagent_flow.py SubagentFlow -o --format gif

# Export as MOV (good for presentations)
manimgl subagent_flow.py SubagentFlow -o --format mov
```

**Still image:**
```bash
# Export just the final frame as PNG
manimgl subagent_flow.py SubagentFlow -s
```

### Common Export Flags

- `-o` or `--write_to_movie`: Writes video file
- `-w` or `--open`: Opens the video after creation
- `-s` or `--save_last_frame`: Saves final frame as image
- `--resolution`: Set output resolution (480p15, 720p30, 1080p60, 1440p60, 2160p60)
- `--format`: Set output format (mp4, mov, gif, png)

### Output Location

By default, files are saved to:
- **Videos**: `my_manim_projects/videos/SubagentFlow/`
- **Images**: `my_manim_projects/images/SubagentFlow/`

The exported files will be ready to use in presentations, websites, documentation, or anywhere else you need them!