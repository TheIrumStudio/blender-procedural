# Blender Procedural

[Work with AI](#work-with-ai) · [Skills and plugins](https://github.com/TheIrumStudio/creative-plugins) · [Gallery and prompts](https://theirumstudio.github.io/creative-plugins/) · [MCP Registry](https://registry.modelcontextprotocol.io/?q=irum-creative-mcp)

[**See the vessel in Ocean Forge**](https://github.com/TheIrumStudio/ocean-forge) · [ZIP](https://github.com/TheIrumStudio/blender-procedural/archive/refs/heads/main.zip)

Build a research vessel from hull sections, rails, winches and a crane, or design a new prop from a small JSON file. Each run produces an editable Blender scene, a static GLB and a geometry report.

[한국어](README.ko.md) · [Shape guide](skills/blender-procedural/references/design.md) · [Codex skill](skills/blender-procedural/SKILL.md) · [License](LICENSE)

![Blender Workbench · Haemu 07](docs/model.jpg)

<details>
<summary>See Haemu 07 underway</summary>

![Haemu 07 research vessel shown in an ocean scene](docs/preview.jpg)

</details>

**Haemu 07** has eight named mesh groups and 48,992 triangles in Blender 5.2.2. The water, lighting and motion in this illustration come from a separate WebGL scene. The generator builds the vessel.

## Try the two examples

Install Blender 5.2 with the glTF exporter and put `blender` on your PATH. From the repository root, run either command in a terminal. The generator uses Blender's bundled Python and needs no API key or external model.

```sh
blender -b --factory-startup --python-exit-code 1 -P skills/blender-procedural/scripts/generate.py -- --haemu --out out/haemu
blender -b --factory-startup --python-exit-code 1 -P skills/blender-procedural/scripts/generate.py -- --design skills/blender-procedural/assets/beacon.json --ao 0.4 --out out/beacon
```

Open `model.blend` in the chosen output folder and use Frame All (Home). For the vessel, try hiding the crane to see how the deck is assembled. Exported `model.glb` has Y up and carries approximate ambient occlusion as vertex colours. The bounds in `report.json` use Blender XYZ, Z up, in metres. Pick a fresh output directory for every run. Existing directories and interactive sessions are rejected.

## Design your own

Copy [beacon.json](skills/blender-procedural/assets/beacon.json) to your project. Change the lantern colour, alter the pylon's profile rings or add a row of supports. Pass the new file to `--design`. The [shape guide](skills/blender-procedural/references/design.md) explains all five primitives and linear repeats. For custom profiles and fittings, use [the Python toolkit](skills/blender-procedural/scripts/meshkit.py) and [vessel recipe](skills/blender-procedural/scripts/haemu.py).

For natural-language design, copy the entire `skills/blender-procedural` directory under your project's `.agents/skills/` and ask Codex to write the design. The standalone CLI reads JSON or runs the Haemu recipe.

> $blender-procedural Build a six-metre harbour beacon with an ivory tapered tower, four brass posts and an orange roof. Save the JSON design, Blender scene and GLB. Verify the height and triangle count.

## Verification and limits

Run `python3 tests/smoke.py --full` with Blender on PATH. Tests cover both designs, invalid geometry instructions and overwrite protection. The exporter checks mesh count, triangle count, normals and colour attributes. These are static visual assets. Intersecting parts and open tubes are possible. Inspect geometry before using it for fabrication or collision.

## Work with AI

Choose **one** setup for your assistant. Run commands in a terminal, reopen your agent, then paste a task below. The examples use local tools and need no paid model API in the scripts.

**Local tools**  Blender 5.2 with the glTF exporter on PATH. Static models.

### Install a plugin or skill

**Claude Code**

```sh
claude plugin marketplace add TheIrumStudio/creative-plugins
claude plugin install blender-procedural@theirumstudio
```

**Codex CLI**

```sh
codex plugin marketplace add TheIrumStudio/creative-plugins
codex plugin add blender-procedural@theirumstudio
```

Register the [studio marketplace](https://github.com/TheIrumStudio/creative-plugins) once per client. For the following clients, run the matching block only.

```sh
# Google Antigravity
agy plugin install https://github.com/TheIrumStudio/blender-procedural

# Gemini CLI
gemini extensions install https://github.com/TheIrumStudio/blender-procedural --ref=v1.1.0

# GitHub Copilot CLI
copilot plugin marketplace add TheIrumStudio/creative-plugins
copilot plugin install blender-procedural@theirumstudio

# Cursor / Agent Skills
npx skills add TheIrumStudio/blender-procedural --skill blender-procedural -a cursor
```

To choose a different agent or skill, run `npx skills add TheIrumStudio/blender-procedural`. Alternatively, copy a complete skill folder from [skills/](skills/) to the project’s `.agents/skills/` or `.claude/skills/` directory. Keep its license and assets.

### Give the agent a task

In Claude Code, use the slash command for the installed plugin. For Codex, use the dollar-prefixed skill name. In Gemini, Antigravity, Copilot or Cursor, ask for the skill by name and paste the task.

**[blender-procedural](skills/blender-procedural/SKILL.md)** · Claude Code `/blender-procedural:blender-procedural` · Codex `$blender-procedural`

> Build the included Haemu research vessel in a fresh output directory. Deliver model.blend, model.glb and report.json. Check for eight mesh groups and 48,992 triangles.

**With your own input**

> Adapt beacon.json into a six-metre ivory beacon with a copper roof. Verify the height and preserve the source design.

For a chat assistant without local execution, attach the relevant SKILL.md or share its link and ask for a plan, file changes and commands. Ask it to label untested steps. A link alone cannot run your local tools.

[Browse all five skills and the optional read-only MCP guide](https://github.com/TheIrumStudio/creative-plugins). [Free for noncommercial use](LICENSE). [Paid written agreement required before commercial use](COMMERCIAL.md).

## Terms

© 2026 The Irum Studio Co., Ltd. Free for [noncommercial use](LICENSE). [Commercial use](COMMERCIAL.md) requires a separate paid written agreement in advance. Blender is a separate dependency and is distributed under its own terms.

Commercial license inquiries and optional use registration: [theirumstudio.com/license](https://theirumstudio.com/license/en/)
