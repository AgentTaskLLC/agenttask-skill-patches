# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/hassancs91/claude-image-generation
- Source: https://github.com/hassancs91/claude-image-generation/tree/f53383149ae3dec1a6bda2527133e3741bd843b0/.claude/skills/level-2-image-generator
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- `scripts/setup.sh` no longer copies a compiled file; it compiles the `gl` package from source, which was the author's own fallback.
- `SKILL.md` asks the user before setup, because it downloads packages and may install system packages.

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 4: the notice line was added
- line 22:

  ````text
  + Tell the user first that setup needs Linux, downloads npm packages and may install system
  + packages with `sudo apt-get`. Run it only after they say yes.
  + 
  ````

- lines 27-28:

  ````text
  - `/home/claude/scene-render/` and drops the bundled prebuilt `gl` binary in
  - place (compiles from source only if the binary fails its smoke test). It also
  + `/home/claude/scene-render/` and builds the `gl` package
  + from source, which takes a few minutes the first time. It also
  ````


`scripts/setup.sh`

- lines 5-7:

  ````text
  - # Strategy: install npm deps with the BUNDLED prebuilt gl binary (instant).
  - # If the smoke test fails (different container/Node ABI), fall back to
  - # compiling headless-gl from source against local Node headers.
  + # Strategy: install npm deps and compile headless-gl from source against local
  + # Node headers. AgentTask's copy has no prebuilt gl binary.
  ````

- lines 48-61:

  ````text
  - # --- gl: bundled binary path ---------------------------------------------------
  - echo "Installing gl (scripts skipped, using bundled binary)..."
  - npm install gl@8.1.6 --ignore-scripts --no-audit --no-fund --loglevel=error
  - mkdir -p node_modules/gl/build/Release
  - cp "$SKILL_DIR/assets/webgl-abi127-linux-x64.node" node_modules/gl/build/Release/webgl.node
  - 
  - if smoke_test; then
  -   touch "$WORKDIR/.setup_done"
  -   echo "SETUP OK (bundled binary)"
  -   exit 0
  - fi
  - 
  - # --- fallback: compile from source --------------------------------------------
  - echo "Bundled binary failed smoke test — compiling headless-gl from source (~2 min)..."
  + # --- gl: compile from source ----------------------------------------------------
  + export npm_config_build_from_source=true
  + echo "Compiling headless-gl from source (~2 min)..."
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

- `assets/webgl-abi127-linux-x64.node`, a compiled program that nobody could read.

## Needs

- Linux with `apt-get`, Node.js, a C++ compiler and Python for the build.
- Setup downloads npm packages (`three`, `pngjs`, `sharp`, `gl`) and may use `sudo` for system packages.
- The folder names in the text (`/home/claude`, `/mnt/user-data/outputs`) are the author's; change them if they do not exist.
