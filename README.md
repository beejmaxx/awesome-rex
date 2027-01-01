# Awesome Rex [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

![awesome-rex: tools, plugins and integrations for Rex](assets/banner.jpg)

A curated list of public tools, plugins, and integrations for Rex, the terminal workspace by Superlogical, built on its documented Lua config, CLI, and server API. Rex is in closed beta, so most of these are early and move fast. *demo* links go to a GIF, video, or screenshot.

## Contents

- [Sessions and workspaces](#sessions-and-workspaces)
- [Recovery](#recovery)
- [Clients](#clients)
- [Coding agents](#coding-agents)
- [Agent dashboards](#agent-dashboards)
- [Editors](#editors)
- [Code review](#code-review)
- [Pickers and navigation](#pickers-and-navigation)
- [Previews and media](#previews-and-media)
- [Themes and appearance](#themes-and-appearance)
- [Workflow utilities](#workflow-utilities)
- [Frameworks](#frameworks)
- [Fun](#fun)
- [Official resources](#official-resources)

## Sessions and workspaces

- [rexkit](https://github.com/snipeship/rexkit) ![Stars](https://img.shields.io/github/stars/snipeship/rexkit?style=social) - Session manager with a file picker and tmux-style keybindings. ([demo](https://github.com/user-attachments/assets/d1d325c4-4cff-4e40-b755-0541d977c1b7))
- [raycast-rex-sessions](https://github.com/esttorhe/raycast-rex-sessions) ![Stars](https://img.shields.io/github/stars/esttorhe/raycast-rex-sessions?style=social) - Raycast extension for switching sessions, sesh entries, and zoxide directories.
- [rex-sessionizer](https://github.com/haxybaxy/rex-sessionizer) ![Stars](https://img.shields.io/github/stars/haxybaxy/rex-sessionizer?style=social) - Floating fzf project picker that opens or creates a directory's session.
- [herdr2rex](https://github.com/tornikegomareli/herdr2rex) ![Stars](https://img.shields.io/github/stars/tornikegomareli/herdr2rex?style=social) - Imports herdr workspaces into Rex, including resumable agent conversations.
- [rex-sessions by arnold-c](https://github.com/arnold-c/rex-sessions) ![Stars](https://img.shields.io/github/stars/arnold-c/rex-sessions?style=social) - Fuzzy session and project picker with pinned sessions and remote servers.
- [resh](https://github.com/CruelAddict/resh) ![Stars](https://img.shields.io/github/stars/CruelAddict/resh?style=social) - Native macOS session manager with project discovery and an agent view.
- [rex-sessions-alfred](https://github.com/LouLouLibs/rex-sessions-alfred) ![Stars](https://img.shields.io/github/stars/LouLouLibs/rex-sessions-alfred?style=social) - Alfred workflow for finding and switching to local and remote Rex tabs.
- [rexp](https://github.com/itsjustaplant/rexp) ![Stars](https://img.shields.io/github/stars/itsjustaplant/rexp?style=social) - Saves and launches project workspaces defined in YAML.
- [sex](https://github.com/rtuszik/sex) ![Stars](https://img.shields.io/github/stars/rtuszik/sex?style=social) - Session picker combining Rex sessions, sesh config, and zoxide directories.
- [rex-sessionizer by 0xViva](https://github.com/0xViva/rex-sessionizer) ![Stars](https://img.shields.io/github/stars/0xViva/rex-sessionizer?style=social) - Fzf project switcher that opens sessions and runs configured commands.
- [hatch](https://github.com/gcacoutinho/rex-hatch) ![Stars](https://img.shields.io/github/stars/gcacoutinho/rex-hatch?style=social) - Creates sessions from per-project Lua layout files, with an fzf picker.
- [ghostmux](https://github.com/jackkeller/ghostmux) ![Stars](https://img.shields.io/github/stars/jackkeller/ghostmux?style=social) - Launches YAML-defined sessions, tabs, and pane layouts on macOS.
- [lazyrex](https://github.com/rbobillot/lazyrex) ![Stars](https://img.shields.io/github/stars/rbobillot/lazyrex?style=social) - Terminal UI for managing sessions, windows, and panes across Rex servers.
- [rex-workspaces](https://github.com/agarun/rex-workspaces) ![Stars](https://img.shields.io/github/stars/agarun/rex-workspaces?style=social) - Saves and launches Rex workspaces with pane layouts, folders, and commands.
- [Raptor](https://github.com/alienxp03/raptor) ![Stars](https://img.shields.io/github/stars/alienxp03/raptor?style=social) - Launcher for macOS that opens Rex sessions, projects, and Git worktrees.
- [summon](https://github.com/juan294/summon) ![Stars](https://img.shields.io/github/stars/juan294/summon?style=social) - CLI that launches multi-pane project workspaces as Rex sessions, with layout presets.
- [rex-projects](https://github.com/almonk/rex-projects) ![Stars](https://img.shields.io/github/stars/almonk/rex-projects?style=social) - Opens sessions in projects and existing or new Git worktrees through native pickers.
- [git-wt](https://github.com/alde/git-wt) ![Stars](https://img.shields.io/github/stars/alde/git-wt?style=social) - Opens Git worktrees in branch tabs grouped into one Rex session per repository.
- [Worktree Launcher](https://github.com/jeremyhiggs/worktree-launcher) ![Stars](https://img.shields.io/github/stars/jeremyhiggs/worktree-launcher?style=social) - Creates or opens Git worktrees and launches a shell or coding agent in Rex from the command palette or a desktop panel.
- [rex-layout](https://github.com/jteer/rex-layout) ![Stars](https://img.shields.io/github/stars/jteer/rex-layout?style=social) - Saves Rex session layouts to files you can version with Git and recreates them on demand.
- [rexinator](https://github.com/alpeshvas/rexinator) ![Stars](https://img.shields.io/github/stars/alpeshvas/rexinator?style=social) - Finds a project by name in Raycast and opens its Rex session or starts one.
- [Glade](https://github.com/getglade/glade) ![Stars](https://img.shields.io/github/stars/getglade/glade?style=social) - Self-hosted SSH gateway that runs each Rex session on a separate machine or container.
- [rex-worktrees](https://github.com/hamedhsn/rex-worktrees) ![Stars](https://img.shields.io/github/stars/hamedhsn/rex-worktrees?style=social) - Herdr-style Git worktree management for Rex, with tags and bulk actions.
- [Agent Sandbox](https://github.com/jeremyhiggs/agent-sandbox) ![Stars](https://img.shields.io/github/stars/jeremyhiggs/agent-sandbox?style=social) - Launches coding agents in persistent Linux sandboxes on Apple silicon Macs and manages them from the Rex command palette.
- [sesh](https://github.com/joshmedeski/sesh) ![Stars](https://img.shields.io/github/stars/joshmedeski/sesh?style=social) - Smart session manager that creates and switches Rex sessions from zoxide directories and configured projects.
- [rex-session-picker](https://github.com/raysuliteanu/rex-session-picker) ![Stars](https://img.shields.io/github/stars/raysuliteanu/rex-session-picker?style=social) - Picker for local and remote Rex sessions and zoxide directories, with fzf and native palette modes.
- [rex-worktree](https://github.com/wuyuxiangX/rex-worktree) ![Stars](https://img.shields.io/github/stars/wuyuxiangX/rex-worktree?style=social) - Maps each Git repository to a Rex session and each worktree to a tab, with native branch pickers, sub-millisecond removal, and `.env` copy hooks. ([demo](https://github.com/wuyuxiangX/rex-worktree/blob/main/docs/preview.png))
- [rex-tidy-sidebar](https://github.com/yuyongyan29-dev/rex-tidy-sidebar) ![Stars](https://img.shields.io/github/stars/yuyongyan29-dev/rex-tidy-sidebar?style=social) - One-shortcut Lua plugin that groups scattered tabs into project sessions, renames, sorts, and optionally collapses others. ([demo](https://github.com/yuyongyan29-dev/rex-tidy-sidebar/blob/main/docs/demo.gif))
- [rex-workspaces by babarot](https://github.com/babarot/rex-workspaces) ![Stars](https://img.shields.io/github/stars/babarot/rex-workspaces?style=social) - Opens each Git repository in its own Rex session with a tab for each worktree.
- [rex-microsandbox](https://github.com/superradcompany/rex-microsandbox) ![Stars](https://img.shields.io/github/stars/superradcompany/rex-microsandbox?style=social) - Launches Rex sessions in local or cloud Microsandbox microVMs.

## Recovery

- [rexume](https://github.com/Entwining/rexume) ![Stars](https://img.shields.io/github/stars/Entwining/rexume?style=social) - Restores agent conversations and routes worker results back to the agent that asked.
- [rexurrect](https://github.com/cemcatik/rexurrect) ![Stars](https://img.shields.io/github/stars/cemcatik/rexurrect?style=social) - Saves and recreates sessions after a crash or reboot, like tmux-resurrect.
- [rex-sessions](https://github.com/AlbertoBarrago/rex-sessions) ![Stars](https://img.shields.io/github/stars/AlbertoBarrago/rex-sessions?style=social) - Saves layouts and working directories before upgrading to a Rex release with built-in session restore.
- [rex-agent-archive](https://github.com/unknowntheory/rex-agent-archive) ![Stars](https://img.shields.io/github/stars/unknowntheory/rex-agent-archive?style=social) - Archives Claude Code and Codex conversations when tabs close, to resume later.
- [rex-agent-resume](https://github.com/YangJonghun/rex-agent-resume) ![Stars](https://img.shields.io/github/stars/YangJonghun/rex-agent-resume?style=social) - Resumes coding agents in their original panes after a server restart on macOS.
- [rex-restore-claude](https://github.com/marfillaster/rex-restore-claude) ![Stars](https://img.shields.io/github/stars/marfillaster/rex-restore-claude?style=social) - Puts a Claude Code resume command in each pane's prompt after a restart.
- [rex-recover](https://github.com/nexxai/rex-recover) ![Stars](https://img.shields.io/github/stars/nexxai/rex-recover?style=social) - Relaunches monitored commands in their original terminals after a Rex server restart.
- [rex-agents](https://github.com/oliver-kriska/rex-agents) ![Stars](https://img.shields.io/github/stars/oliver-kriska/rex-agents?style=social) - Restores Claude Code and Amp conversations after restarts and saves projects to reopen later.
- [rex-resurrect](https://github.com/ekristen/rex-resurrect) ![Stars](https://img.shields.io/github/stars/ekristen/rex-resurrect?style=social) - Resumes Claude Code, Codex, and Copilot CLI conversations in their original panes after restarts.
- [nvim-osc7577](https://github.com/jeffrom/nvim-osc7577) ![Stars](https://img.shields.io/github/stars/jeffrom/nvim-osc7577?style=social) - Lets Rex resume Neovim sessions through OSC 7577.
- [opencode-osc7577](https://github.com/oriori1703/opencode-osc7577) ![Stars](https://img.shields.io/github/stars/oriori1703/opencode-osc7577?style=social) - Lets Rex restore each pane’s OpenCode session through OSC 7577.
- [rxr](https://github.com/iTofu/rxr) ![Stars](https://img.shields.io/github/stars/iTofu/rxr?style=social) - Keeps per-pane command history and prefills agent resume commands in zsh after a Rex server restart.
- [rex-claude-history](https://github.com/hermanschutte/rex-claude-history) ![Stars](https://img.shields.io/github/stars/hermanschutte/rex-claude-history?style=social) - Lists closed Claude Code sessions from local and remote Rex hosts in the command palette and reopens one in a new tab.
- [rex-agent-resume by wuyuxiangX](https://github.com/wuyuxiangX/rex-agent-resume) ![Stars](https://img.shields.io/github/stars/wuyuxiangX/rex-agent-resume?style=social) - Restores `agy`, `codex`, `pi`, and built-in coding agents across Rex restarts with tiered permission matching and proxy environment preservation.
- [memex](https://github.com/nicosuave/memex/blob/main/docs/rex.md) - Searches past coding agent sessions from a Rex pane and resumes a conversation in a new tab or jumps to its running pane.
- [rex-extras](https://github.com/yclian/skills/blob/master/rex-extras/references/agy-resume.md) - Restores each pane's Antigravity CLI (`agy`) conversation after a Rex server restart.

## Clients

- [RexPocket](https://github.com/leizhiyuan/rexpocket) ![Stars](https://img.shields.io/github/stars/leizhiyuan/rexpocket?style=social) - Android client for browsing sessions and sending input (build from source).
- [Rexling](https://github.com/shulhi/rexling) ![Stars](https://img.shields.io/github/stars/shulhi/rexling?style=social) - Unofficial Android client for Rex terminals across servers over Tailscale.
- [rexc](https://github.com/Nam0101/rexc) ![Stars](https://img.shields.io/github/stars/Nam0101/rexc?style=social) - Android client with sessions, terminals, and an inbox for blocked agents.
- [Rhubarb](https://github.com/Joshua-Wise/rhubarb) ![Stars](https://img.shields.io/github/stars/Joshua-Wise/rhubarb?style=social) - Unofficial Android client with live terminals and agent alerts over Tailscale.
- [rexia](https://github.com/hackrdotsh/rexia) ![Stars](https://img.shields.io/github/stars/hackrdotsh/rexia?style=social) - Unofficial native Linux client built on GPUI, themed by Noctalia (build from source).
- [Chompy](https://github.com/jeffarese/chompy) ![Stars](https://img.shields.io/github/stars/jeffarese/chompy?style=social) - Unofficial Android client with an agent board and terminal access across Rex servers.
- [Rexling M](https://github.com/mikeyobrien/rexling) ![Stars](https://img.shields.io/github/stars/mikeyobrien/rexling?style=social) - Android fork of Rexling with a unified switcher and layouts for phones and foldables.
- [ColliePWA](https://github.com/AltanS/collie) ![Stars](https://img.shields.io/github/stars/AltanS/collie?style=social) - Self-hosted mobile web app with experimental support for reading and replying to agents in Rex.
- [Chuchu](https://github.com/jossephus/chuchu) ![Stars](https://img.shields.io/github/stars/jossephus/chuchu?style=social) - Android SSH client with a built-in Rex connection for browsing sessions and opening panes over Tailscale.
- [rweb](https://github.com/lexlapax/rweb) ![Stars](https://img.shields.io/github/stars/lexlapax/rweb?style=social) - Web client for viewing and controlling Rex sessions from a phone, tablet, or laptop.
- [Velo](https://github.com/yhzion/velo-android) ![Stars](https://img.shields.io/github/stars/yhzion/velo-android?style=social) - Android client for interacting with remote Rex terminal panes and opening forwarded localhost links.
- [Rex Rune](https://github.com/shuv1337/rex-rune) ![Stars](https://img.shields.io/github/stars/shuv1337/rex-rune?style=social) - Unofficial native Linux client for working in local and remote Rex sessions. ([demo](https://github.com/shuv1337/rex-rune/blob/master/docs/screenshot.png))
- [Rex Zero](https://github.com/catoncat/rex-zero) ![Stars](https://img.shields.io/github/stars/catoncat/rex-zero?style=social) - Native 30fps client for the M5Stack CardputerZero handheld with libghostty-vt, built-in Tailscale, Rime Pinyin, and voice dictation. ([demo](https://github.com/catoncat/rex-zero/blob/main/store/social-preview.png))
- [Rexorz](https://github.com/Gubarz/rexorz) ![Stars](https://img.shields.io/github/stars/Gubarz/rexorz?style=social) - Unofficial desktop client for local and remote Rex sessions, and builds for Linux, Windows, and macOS. ([demo](https://github.com/Gubarz/rexorz/blob/main/assets/workspace.png))
- [Little Arms](https://github.com/ryanrhughes/little-arms) ![Stars](https://img.shields.io/github/stars/ryanrhughes/little-arms?style=social) - Unofficial native Linux Wayland client built with Qt 6 Quick, Rust, and libghostty-vt, with Omarchy theme sync.
- [TermRover](https://termrover.sh/blog/rex-on-android-and-ios/) - Opens Rex sessions over SSH on iOS and Android, with native panes you can split, resize, and rearrange by touch.
- [Cornerman](https://github.com/bp-behrooz/cornerman) ![Stars](https://img.shields.io/github/stars/bp-behrooz/cornerman?style=social) - Overlays Rex agent terminals on games in Steam Game Mode and Big Picture Mode.
- [PuddleJumper](https://github.com/undefinedopcode/puddle-jumper) ![Stars](https://img.shields.io/github/stars/undefinedopcode/puddle-jumper?style=social) - Opens local and remote Rex sessions as tabs and split panes on Linux and macOS.
- [Herdr Mobile Relay](https://github.com/0cv/herdr-mobile-relay/blob/HEAD/docs/rex.md) - Mobile web app for managing Rex sessions and replying to agents across machines.
- [rextile](https://github.com/JRMurr/rextile) ![Stars](https://img.shields.io/github/stars/JRMurr/rextile?style=social) - Tiles Rex panes as Ghostty windows in Hyprland, with one workspace per tab.
- [Rex Float](https://github.com/wwydmanski/rex-float) ![Stars](https://img.shields.io/github/stars/wwydmanski/rex-float?style=social) - Floating macOS panel on a hotkey, a fuller replacement for Rex's quick terminal, with sessions, tabs, splits, and remote hosts. ([demo](https://github.com/wwydmanski/rex-float/blob/main/images/rex-float.png))
- [rex-mobile](https://github.com/OmerOz007/rex-mobile) ![Stars](https://img.shields.io/github/stars/OmerOz007/rex-mobile?style=social) - Connects to a running Rex terminal from a mobile web browser.
- [awaex](https://github.com/WWW4R4E/awaex) ![Stars](https://img.shields.io/github/stars/WWW4R4E/awaex?style=social) - Third-party Rex desktop client built with AwAUI and .NET 11.
- [dinorex](https://github.com/flozero/dinorex) ![Stars](https://img.shields.io/github/stars/flozero/dinorex?style=social) - Unofficial native Linux client for Wayland with split panes and support for local and remote Rex sessions.
- [Rex Blood](https://github.com/archcorsair/rex-blood) ![Stars](https://img.shields.io/github/stars/archcorsair/rex-blood?style=social) - Unofficial Linux client for local and remote Rex sessions on Wayland and X11.

## Coding agents

- [rex-agent-kit](https://github.com/theJiawen/rex-agent-kit) ![Stars](https://img.shields.io/github/stars/theJiawen/rex-agent-kit?style=social) - Tiles every tab into one grid and back, plus a key for a Claude Code tab. ([demo](https://github.com/theJiawen/rex-agent-kit/blob/main/docs/agent-wall.gif))
- [ah](https://github.com/david-crespo/ah) ![Stars](https://img.shields.io/github/stars/david-crespo/ah?style=social) - HTML tools such as dashboards and diff viewers that talk back to your agent. ([demo](https://github.com/david-crespo/ah#readme))
- [Amber](https://amber.benhid.dev/) - Suggests `CLAUDE.md` changes when a Claude Code session goes idle.
- [Pi runbook](https://github.com/polohi98/dotfiles/tree/main/.pi/agent/extensions/runbook) - Turns commands from Pi agents into steps you run, paste, or copy.
- [rexgram](https://github.com/beejmaxx/rexgram) ![Stars](https://img.shields.io/github/stars/beejmaxx/rexgram?style=social) - Talk to the Claude Code and Codex agents in your panes from Telegram.
- [rex-launch](https://github.com/nicosuave/rex-launch) ![Stars](https://img.shields.io/github/stars/nicosuave/rex-launch?style=social) - Popup that launches Claude Code or Codex with a prompt in a new Git worktree.
- [rex-mcp-bridge](https://github.com/fatwang2/rex-mcp-bridge) ![Stars](https://img.shields.io/github/stars/fatwang2/rex-mcp-bridge?style=social) - MCP server that lets agents read and run commands in visible Rex windows.
- [rex-agent-relay](https://github.com/civitaspo/rex-agent-relay) ![Stars](https://img.shields.io/github/stars/civitaspo/rex-agent-relay?style=social) - Relays turns and changed files between paired Claude Code and Codex agents.
- [Rex extensions for Claude Code](https://github.com/evgeny-golubev/raptorpack) ![Stars](https://img.shields.io/github/stars/evgeny-golubev/raptorpack?style=social) - Adds an activity sidecar, conversation recovery, and file previews on macOS.
- [clnkr](https://github.com/clnkr-ai/clnkr) ![Stars](https://img.shields.io/github/stars/clnkr-ai/clnkr?style=social) - Coding agent CLI that reports its state to Rex's status indicators.
- [hermes-rex](https://github.com/vanhoof/hermes-rex) ![Stars](https://img.shields.io/github/stars/vanhoof/hermes-rex?style=social) - Hermes Agent plugin for Rex program status and pane context.
- [rex-grokbot-bridge](https://github.com/smarzban/rex-grokbot-bridge) ![Stars](https://img.shields.io/github/stars/smarzban/rex-grokbot-bridge?style=social) - MCP and webhook bridge that lets Grok Bot inspect and control Rex panes.
- [tr3x](https://github.com/macnason/tr3x) ![Stars](https://img.shields.io/github/stars/macnason/tr3x?style=social) - Shows T3 Code conversations as Rex tabs, with replies sent back to T3.
- [barbasol-can](https://github.com/pthm/barbasol-can) ![Stars](https://img.shields.io/github/stars/pthm/barbasol-can?style=social) - Moves Claude Code, Codex, and OpenCode conversations to another Rex host.
- [rex-claude](https://www.aitmpl.com/component/skill/productivity/rex-claude) - Claude Code skill that opens and drives other Claude Code sessions in panes.
- [pi-rex-agents](https://github.com/JohnWJ-co/pi-rex-agents) ![Stars](https://img.shields.io/github/stars/JohnWJ-co/pi-rex-agents?style=social) - Runs Pi subagents in Rex panes, tabs, or minimized layers and returns results automatically.
- [rexagents](https://github.com/fcibecchini/rexagents) ![Stars](https://img.shields.io/github/stars/fcibecchini/rexagents?style=social) - Opens Claude Code background sessions in Rex panes and reports their Activity status.
- [pi-rex-terminal](https://github.com/schpet/pi-rex-terminal) ![Stars](https://img.shields.io/github/stars/schpet/pi-rex-terminal?style=social) - Pi extension that opens your own shell through Rex in the agent's input area. ([demo](https://github.com/schpet/pi-rex-terminal/blob/main/docs/assets/pi-rex-terminal-demo.mp4))
- [rex-teams](https://github.com/campfireshuffle/rex-teams) ![Stars](https://img.shields.io/github/stars/campfireshuffle/rex-teams?style=social) - Skill that lets agents spawn subagents in Rex tabs and collect their reports. ([demo](https://github.com/campfireshuffle/rex-teams/blob/main/media/hero.webp))
- [rex-config](https://github.com/johnstegeman/rex-config) ![Stars](https://img.shields.io/github/stars/johnstegeman/rex-config?style=social) - Claims beads and launches agents in new worktree tabs using worktrunk and native prompts.
- [pi-rex-agents by maxpaulus43](https://github.com/maxpaulus43/pi-rex-agents) ![Stars](https://img.shields.io/github/stars/maxpaulus43/pi-rex-agents?style=social) - Launches named Pi subagents in interactive panes on local or remote Rex hosts.
- [pi-rex-btw](https://github.com/maxpaulus43/pi-rex-btw) ![Stars](https://img.shields.io/github/stars/maxpaulus43/pi-rex-btw?style=social) - Opens a floating Pi side chat while keeping the main conversation in its pane.
- [pi-rex-shell](https://github.com/maxpaulus43/pi-rex-shell) ![Stars](https://img.shields.io/github/stars/maxpaulus43/pi-rex-shell?style=social) - Runs background shell jobs in interactive Rex panes and returns their output to Pi.
- [rex-tg](https://github.com/arrokh/rex-tg) ![Stars](https://img.shields.io/github/stars/arrokh/rex-tg?style=social) - Connects Telegram topics to Pi, Claude Code, and Codex sessions running in Rex on a Mac.
- [rex-gascity](https://github.com/docbobo/rex-gascity) ![Stars](https://img.shields.io/github/stars/docbobo/rex-gascity?style=social) - Runs Gas City agents in native Rex panes.
- [Agent Letterbox for Rex](https://github.com/SimonMallas/agent-letterbox-rex) ![Stars](https://img.shields.io/github/stars/SimonMallas/agent-letterbox-rex?style=social) - Delivers local messages between coding agents and alerts recipients in their Rex panes.
- [mic-serve](https://github.com/slevin-7/mic-serve) ![Stars](https://img.shields.io/github/stars/slevin-7/mic-serve?style=social) - Forwards Mac microphone audio over SSH for Claude Code dictation in remote Linux Rex sessions.
- [rex-crew](https://github.com/slevin-7/rex-crew) ![Stars](https://img.shields.io/github/stars/slevin-7/rex-crew?style=social) - Delegates tasks to Claude Code or Codex workers in local or remote Rex panes and collects their reports.
- [bullpen](https://github.com/jacobabahn/bullpen) ![Stars](https://img.shields.io/github/stars/jacobabahn/bullpen?style=social) - Runs each coding task in its own Rex pane and Git worktree and tracks progress on a live board.
- [rex-pack](https://github.com/boundsj/rex-pack) ![Stars](https://img.shields.io/github/stars/boundsj/rex-pack?style=social) - Runs coding agents in parallel Rex panes and returns their results to the coordinating agent.
- [Claude Code session replay](https://github.com/DareDev256/claude-code-session-replay) ![Stars](https://img.shields.io/github/stars/DareDev256/claude-code-session-replay?style=social) - Replays recordings from multiple Rex panes on a synchronized timeline and marks edits to the same file.
- [Namedrop](https://github.com/ericbust/namedrop/blob/HEAD/docs/rex.md) - Lets agents send requests and replies between named Rex panes using @mentions.
- [tackroom](https://github.com/yourconscience/tackroom) ![Stars](https://img.shields.io/github/stars/yourconscience/tackroom?style=social) - Syncs skills, MCP servers and hooks across coding agents, with a Rex workspace for its status and crons.
- [ah01](https://github.com/m01n-digital/ah01) ![Stars](https://img.shields.io/github/stars/m01n-digital/ah01?style=social) - Multi-agent conductor (pronounced "ahoy") that runs Claude Code, Codex, and Antigravity in visible panes, with a live board, a mobile PWA, and cross-model review. ([demo](https://ah01.m01n.com/assets/media/ah01-action-demo.mp4))
- [agent-deck](https://github.com/ryanjayleyva/agent-deck) ![Stars](https://img.shields.io/github/stars/ryanjayleyva/agent-deck?style=social) - Terminal picker that starts a coding agent and hands sessions off between agents.
- [rex-blockyank](https://github.com/xiahuaaaa/rex-blockyank) ![Stars](https://img.shields.io/github/stars/xiahuaaaa/rex-blockyank?style=social) - Pure-Lua plugin that copies cross-session pane references, verified agent transcript paths, and screen snapshots to the system clipboard.
- [rex-agent-fork](https://github.com/Graffioh/rex-agent-fork) ![Stars](https://img.shields.io/github/stars/Graffioh/rex-agent-fork?style=social) - Forks a coding agent session into a new Rex pane with selected text as the prompt.
- [Effort](https://github.com/connorbell133/Effort) ![Stars](https://img.shields.io/github/stars/connorbell133/Effort?style=social) - Runs Claude Code and Codex in parallel Rex panes with a shared inbox for questions and reports.
- [rexcraft](https://github.com/prashanth-cn/rexcraft) ![Stars](https://img.shields.io/github/stars/prashanth-cn/rexcraft?style=social) - Adds keyboard shortcuts for launching and switching between agents in splits, floating panes, and tabs.
- [agentbus](https://github.com/stianfro/agentbus) ![Stars](https://img.shields.io/github/stars/stianfro/agentbus?style=social) - Discovers coding agents in Rex panes and wakes idle agents when messages arrive.
- [agent-hub](https://github.com/oliver-kriska/agent-hub) ![Stars](https://img.shields.io/github/stars/oliver-kriska/agent-hub?style=social) - Routes questions and replies between local coding agents and shows their Rex pane activity.
- [agentmemory](https://github.com/rohitg00/agentmemory/tree/main/integrations/rex) - Adds Rex command palette actions to save and search memories shared by coding agents.
- [rex-approve](https://github.com/rashedInt32/rex-approve) ![Stars](https://img.shields.io/github/stars/rashedInt32/rex-approve?style=social) - Lets you approve or deny Claude Code permission requests from any Rex session on macOS.
- [rex-agent-teams](https://github.com/standard-envs/rex-agent-teams) ![Stars](https://img.shields.io/github/stars/standard-envs/rex-agent-teams?style=social) - Coordinates coding agents in separate Rex panes with a shared task board and messaging.
- [cue](https://github.com/christopherlai/cue#rex) - Lets you pick a saved prompt from the Rex command palette and paste it into the focused pane.
- [botline](https://github.com/alexeira/botline) ![Stars](https://img.shields.io/github/stars/alexeira/botline?style=social) - Sends messages from a Rex pane to your Grok Bot agents and shows their replies there, without giving the bot control of your terminal; every exchange is logged to local SQLite.
- [stampede](https://github.com/vib-z/stampede) ![Stars](https://img.shields.io/github/stars/vib-z/stampede?style=social) - Gives one task to a lead agent that adds Claude Code or Codex workers in Rex panes when that helps and asks before a merge, deploy, or spend.
- [Kekkai](https://github.com/habituallyidle/kekkai) ![Stars](https://img.shields.io/github/stars/habituallyidle/kekkai?style=social) - Runs coding agents in Firecracker sandboxes on a Linux host, with command palette actions that make, attach to, and destroy them. ([demo](https://github.com/habituallyidle/kekkai/blob/main/assets/rex-palette.png))
- [muse-rex-bridge](https://github.com/cmaguire001/muse-rex-bridge) ![Stars](https://img.shields.io/github/stars/cmaguire001/muse-rex-bridge?style=social) - Lets Claude list, capture, watch, and send guarded input to Rex sessions over SSH or Tailscale.
- [pi-rex](https://github.com/dimasorik/pi-rex) ![Stars](https://img.shields.io/github/stars/dimasorik/pi-rex?style=social) - Pi extension that runs long commands in a pane below Pi and returns their exit code and output to the agent.
- [rex-projects](https://github.com/dhiaayachi/rex-projects) ![Stars](https://img.shields.io/github/stars/dhiaayachi/rex-projects?style=social) - Plans a project with you, then runs each task with a short-lived Claude Code, Codex, or opencode agent in its own worktree, with a live dashboard. ([demo](https://github.com/dhiaayachi/rex-projects/blob/main/docs/dashboard.png))
- [rex-routines](https://github.com/hermanschutte/rex-routines) ![Stars](https://img.shields.io/github/stars/hermanschutte/rex-routines?style=social) - Starts saved prompts for coding agents in Rex tabs, by hand or on a cron schedule, with a live status view.
- [rex-sidebar](https://github.com/HanryYu/rex-sidebar) ![Stars](https://img.shields.io/github/stars/HanryYu/rex-sidebar?style=social) - Right-hand workspace sidebar (Rex 1.1 native Lua block & Ratatui TUI) beside coding agents for Git diffs, commit history, GitHub PR checks and reviews, subagents, project scripts, and live task controls. ([demo](https://github.com/HanryYu/rex-sidebar/blob/main/docs/sidebar-overview.png))
- [rex-reload-pi](https://github.com/georgeharker/rex-reload-pi) ![Stars](https://img.shields.io/github/stars/georgeharker/rex-reload-pi?style=social) - Sends `/reload` to every idle Pi agent pane from one command palette action.
- [crest](https://github.com/dcadenas/crest) ![Stars](https://img.shields.io/github/stars/dcadenas/crest?style=social) - Durable inter-agent messaging, obligations, and cross-host coordination over Rex.
- [Axel](https://github.com/lgalabru/axel) ![Stars](https://img.shields.io/github/stars/lgalabru/axel?style=social) - Runs named coding agents in Rex and lets one agent hand a task to another in the same persistent thread.
- [rex-collab](https://github.com/tinytub/rex-collab) ![Stars](https://img.shields.io/github/stars/tinytub/rex-collab?style=social) - Assigns tasks to new or running coding agents in Rex panes and collects their reports.
- [Roar](https://github.com/zblauser/Roar) ![Stars](https://img.shields.io/github/stars/zblauser/Roar?style=social) - Reads agent replies aloud and transcribes your speech into the agent’s Rex pane.
- [rex-develop](https://github.com/captjt/rex-develop) ![Stars](https://img.shields.io/github/stars/captjt/rex-develop?style=social) - Runs agents in Rex to turn assigned Linear or GitHub issues into draft pull requests.
- [Muster](https://github.com/aacruzgon/muster/tree/main/tools/rex-agent) - Assigns tasks from a shared queue to coding agents in Rex tabs across machines.
- [agentchute-rex](https://github.com/AlexAvilov/agentchute-rex) - Simple and flexible mail for teams of coding agents in Rex: Claude Code, Codex, Grok and Antigravity work together on a project in teams of any size. ([demo](https://github.com/AlexAvilov/agentchute-rex/blob/main/docs/demo.gif))

## Agent dashboards

- [rex-radar](https://github.com/hecspc/rex-radar) ![Stars](https://img.shields.io/github/stars/hecspc/rex-radar?style=social) - Menu bar, widget, iPhone, and Watch apps for Claude agents (build from source). ([demo](https://github.com/hecspc/rex-radar/blob/main/docs/screenshots/mac-panel.png))
- [rexboard](https://github.com/vanducng/rexboard) ![Stars](https://img.shields.io/github/stars/vanducng/rexboard?style=social) - Attention board showing which agent panes are waiting, and for how long. ([demo](https://github.com/vanducng/rexboard/blob/main/docs/assets/demo.gif))
- [cheap-rex-display](https://github.com/yethranayeh/cheap-rex-display) ![Stars](https://img.shields.io/github/stars/yethranayeh/cheap-rex-display?style=social) - ESP32 desk display that shows agent status and blinks when one needs you. ([demo](https://res.cloudinary.com/drwbqceye/image/upload/v1792852978/opencode-status-cycle_r6f1ad.webp))
- [ai-usage](https://github.com/trishtzy/ai-usage) ![Stars](https://img.shields.io/github/stars/trishtzy/ai-usage?style=social) - Tracks Claude Code, Codex, and other AI usage limits inside Rex. ([demo](https://github.com/trishtzy/ai-usage/blob/main/ai-usage-demo.gif))
- [rex-usage](https://github.com/AlbertoBarrago/rex-usage) ![Stars](https://img.shields.io/github/stars/AlbertoBarrago/rex-usage?style=social) - Claude Code and Codex usage dashboard with token charts and cost estimates.
- [Shepherd](https://github.com/getshepherd/shepherd) ![Stars](https://img.shields.io/github/stars/getshepherd/shepherd?style=social) - Desktop agent dashboard with an experimental Rex backend on macOS.
- [Opscope mux-activity](https://github.com/stealth-factory/opscope/tree/main/widgets/src/widgets/mux-activity) - Lists Rex agents and processes by how much attention they need.
- [rexpad](https://github.com/almonk/rexpad) ![Stars](https://img.shields.io/github/stars/almonk/rexpad?style=social) - Live agent todo lists rendered beside the agent.
- [rex-micro](https://github.com/JiehoonKwak/rex-micro) ![Stars](https://img.shields.io/github/stars/JiehoonKwak/rex-micro?style=social) - Turns a Work Louder Codex Micro into an agent status display and controller.
- [rexq](https://github.com/tfcace/rexq) ![Stars](https://img.shields.io/github/stars/tfcace/rexq?style=social) - Floating inbox for questions and decisions from Claude Code and Pi.
- [Tea](https://github.com/ianiv/tea) ![Stars](https://img.shields.io/github/stars/ianiv/tea?style=social) - Menu bar monitor for macOS that jumps to Claude Code panes (build from source).
- [agentmeter](https://github.com/SaeedNoshadi89/agentmeter) ![Stars](https://img.shields.io/github/stars/SaeedNoshadi89/agentmeter?style=social) - Shows remaining Claude Code and Codex usage limits in a popup or pane.
- [Rex's Tail](https://github.com/travelingflwr/rex-tail) ![Stars](https://img.shields.io/github/stars/travelingflwr/rex-tail?style=social) - Panel beside Rex on macOS showing agent activity and weather (build from source).
- [rex-agents](https://github.com/irfn/rex-agents) ![Stars](https://img.shields.io/github/stars/irfn/rex-agents?style=social) - Agent sidebar across hosts that jumps to agents waiting for input.
- [DeckShep](https://github.com/kotler/DeckShep) ![Stars](https://img.shields.io/github/stars/kotler/DeckShep?style=social) - Stream Deck controller for Codex and Claude Code sessions in Rex on macOS.
- [magi](https://github.com/felitrejos/magi) ![Stars](https://img.shields.io/github/stars/felitrejos/magi?style=social) - Monitors and controls Claude Code and Codex sessions across machines from a Rex pane.
- [agyscope](https://github.com/daehyeok/agyscope) ![Stars](https://img.shields.io/github/stars/daehyeok/agyscope?style=social) - Floating panel showing Antigravity (`agy`) subagent trees and live transcripts across hosts. ([demo](https://github.com/daehyeok/agyscope/blob/main/docs/demo.gif))
- [Creator Micro for AI agents](https://github.com/codwats/creator-micro-agents) ![Stars](https://img.shields.io/github/stars/codwats/creator-micro-agents?style=social) - Displays Rex agent status on a Work Louder Creator Micro v1 and jumps to the agent needing attention.
- [Plannotator Inbox](https://github.com/backnotprop/plannotator#plannotator-inbox) - Collects agent questions and files for review and lets you jump to the agent’s Rex pane.
- [Nudge Lamp](https://github.com/yoshimoriryu/nudge-lamp) ![Stars](https://img.shields.io/github/stars/yoshimoriryu/nudge-lamp?style=social) - Menu bar app for macOS that flags Claude Code sessions needing attention and jumps to their Rex tabs.
- [rex-agent-status](https://github.com/nchandar/rex-agent-status) ![Stars](https://img.shields.io/github/stars/nchandar/rex-agent-status?style=social) - Shows coding agents’ activity and usage in a Rex pane and lets you jump to each agent’s tab.
- [board-tui](https://github.com/fatwang2/board-tui) ![Stars](https://img.shields.io/github/stars/fatwang2/board-tui?style=social) - Opens Vercel Board dashboards, live agent activity, and pending decisions from the Rex command palette.
- [rex-tree](https://github.com/travelingflwr/rex-tree) ![Stars](https://img.shields.io/github/stars/travelingflwr/rex-tree?style=social) - Live file tree in a pane beside Claude Code that lights up the files it reads and edits, with Git status.
- [opencode-automations-rex](https://github.com/MarkusZoppelt/opencode-automations-rex) ![Stars](https://img.shields.io/github/stars/MarkusZoppelt/opencode-automations-rex?style=social) - Dashboard pane and palette actions for scheduled OpenCode automations, with drawn timelines and AI summaries. ([demo](https://github.com/MarkusZoppelt/opencode-automations-rex/blob/main/docs/wide.png))
- [rex-orb](https://github.com/alecharmon/rex-orb) ![Stars](https://img.shields.io/github/stars/alecharmon/rex-orb?style=social) - Pins one Rex session to the sidebar as a live status orb and jumps to it on click or hotkey.
- [Pulse](https://github.com/tommyent/pulse) ![Stars](https://img.shields.io/github/stars/tommyent/pulse?style=social) - Shows agent status across Macs in a floating ring and opens the selected agent’s Rex pane.
- [attn](https://github.com/samsar/attn) ![Stars](https://img.shields.io/github/stars/samsar/attn?style=social) - Groups agents by status in a terminal dashboard and jumps to their Rex tabs.
- [Conn](https://github.com/claytoncasey01/conn) ![Stars](https://img.shields.io/github/stars/claytoncasey01/conn?style=social) - Local dashboard for tracking Claude Code sessions, launching them in Rex, and replying to them.
- [alto](https://github.com/milesquarecomputerco/alto) ![Stars](https://img.shields.io/github/stars/milesquarecomputerco/alto?style=social) - Launches and tracks Claude Code in a separate Rex tab and Git worktree per Linear issue.
- [Agents for Rex](https://github.com/junr03/rex-agents) ![Stars](https://img.shields.io/github/stars/junr03/rex-agents?style=social) - Native Rex block for monitoring coding agents across hosts and jumping to their panes.
- [Agent Usage](https://github.com/Entwining/rex-plugins#agent_usage) - Compares coding agent quotas and reset times across Rex hosts on macOS.
- [RexBar](https://github.com/invm/rexbar) ![Stars](https://img.shields.io/github/stars/invm/rexbar?style=social) - Touch Bar app for macOS that shows the status of each tab in the current Rex session and jumps to a tab on tap. ([demo](https://github.com/invm/rexbar/blob/master/docs/touchbar.png))
- [Rex Lights](https://github.com/rampagege/rex-lights) ![Stars](https://img.shields.io/github/stars/rampagege/rex-lights?style=social) - Floating light bar, menu bar icon and desktop pet for macOS showing each agent's status, with terminal previews you can answer prompts from. ([demo](https://github.com/rampagege/rex-lights/blob/main/docs/media/bar-en.webp))
- [Rex Deck](https://github.com/AlexMC/rex-deck) ![Stars](https://img.shields.io/github/stars/AlexMC/rex-deck?style=social) - Stream Deck+ plugin for macOS that pins panes to keys, shows each agent's state, and jumps to the ones waiting on you.
- [faceplate](https://github.com/vib-z/faceplate) ![Stars](https://img.shields.io/github/stars/vib-z/faceplate?style=social) - Live terminal dashboards of your agents beside data from MCP tools, commands, and files, opened in a split pane, with a JSON feed agents read. ([demo](https://github.com/vib-z/faceplate/blob/main/docs/media/agents.gif))
- [Hoopoe](https://github.com/garrensmith/hoopoe) ![Stars](https://img.shields.io/github/stars/garrensmith/hoopoe?style=social) - Todo list in a side panel that you and your coding agent both edit, with one list per project. ([demo](https://github.com/garrensmith/hoopoe/blob/main/assets/demo.png))
- [rex-manager](https://github.com/codingstark-dev/rex-manager) ![Stars](https://img.shields.io/github/stars/codingstark-dev/rex-manager?style=social) - Terminal manager for Claude Code agents with an inbox, branch graph, PR review and merge, handoff to another agent, and a step-by-step timeline. ([demo](https://github.com/codingstark-dev/rex-manager/blob/master/docs/screenshots/1-agents.png))
- [fanclub](https://github.com/NMitchem/fanclub) ![Stars](https://img.shields.io/github/stars/NMitchem/fanclub?style=social) - Shows the memory and CPU each Claude Code session uses on macOS, with the builds, tests, and servers it started.
- [rex-bots](https://github.com/xiahuaaaa/rex-bots) ![Stars](https://img.shields.io/github/stars/xiahuaaaa/rex-bots?style=social) - Runs up to four coding agents in isolated Git worktrees and shows their progress in a terminal dashboard.
- [rex-kanban](https://github.com/audreyt/rex-kanban) ![Stars](https://img.shields.io/github/stars/audreyt/rex-kanban?style=social) - Terminal board where agents ask and wait for your answer, with approval rules proved in Bend.
- [rex-tracker](https://github.com/mgarabed/rex-tracker) ![Stars](https://img.shields.io/github/stars/mgarabed/rex-tracker?style=social) - Beads (`bd`) issue board that kicks off agents in new tabs and shows which one needs you, what's ready, and what's blocked. ([demo](https://github.com/mgarabed/rex-tracker/blob/main/docs/list.png))
- [rex-inbox](https://github.com/captjt/rex-inbox) ![Stars](https://img.shields.io/github/stars/captjt/rex-inbox?style=social) - Collects questions, permission requests, and messages from Rex agents in one inbox on your Mac or phone.
- [Wheelhouse](https://github.com/captjt/wheelhouse) ![Stars](https://img.shields.io/github/stars/captjt/wheelhouse?style=social) - Tracks each Rex agent’s work and lets you review pull requests from your Mac or phone.
- [rex-agent-dash](https://github.com/fujingzhai/youxia-rex-plugins/tree/main/rex-agent-dash#english) - Chinese-language sidebar for jumping to earlier agent prompts and tracking usage and costs in Rex.
- [rex-agent-sidebar](https://github.com/NakamaDevs/rex-agent-sidebar) ![Stars](https://img.shields.io/github/stars/NakamaDevs/rex-agent-sidebar?style=social) - Shows Claude Code and Codex conversations and permission requests in a sidebar on Apple silicon Macs.

## Editors

- [rex-navigator.nvim](https://github.com/baggiponte/rex-navigator.nvim) ![Stars](https://img.shields.io/github/stars/baggiponte/rex-navigator.nvim?style=social) - `Ctrl-h/j/k/l` across Neovim windows and Rex panes, like vim-tmux-navigator. ([demo](https://github.com/baggiponte/rex-navigator.nvim/blob/main/docs/assets/navigation.gif))
- [smart-splits-backend-rex](https://github.com/rawnly/smart-splits-backend-rex) ![Stars](https://img.shields.io/github/stars/rawnly/smart-splits-backend-rex?style=social) - Rex backend for smart-splits.nvim: navigate and resize across Neovim and Rex.
- [nvim-rex](https://github.com/theboxer/nvim-rex) ![Stars](https://img.shields.io/github/stars/theboxer/nvim-rex?style=social) - Seamless navigation between Neovim and Rex.
- [neorex](https://github.com/alexrlocke/neorex) ![Stars](https://img.shields.io/github/stars/alexrlocke/neorex?style=social) - Neovim frontend for macOS that maps editor splits to Rex panes.
- [colorrex.nvim](https://github.com/reklai/colorrex.nvim) ![Stars](https://img.shields.io/github/stars/reklai/colorrex.nvim?style=social) - Neovim colorscheme built from Rex's terminal palette, updated live.
- [navigator.nvim](https://github.com/omenlog/neovim-navigator) ![Stars](https://img.shields.io/github/stars/omenlog/neovim-navigator?style=social) - Moves focus between Neovim splits and Rex panes with the same keys.
- [lazyrex.nvim](https://github.com/omenlog/lazyrex) ![Stars](https://img.shields.io/github/stars/omenlog/lazyrex?style=social) - Persistent LazyGit float that opens files in the originating Neovim.
- [vim-rex-navigator](https://github.com/pankrashin/vim-rex-navigator) ![Stars](https://img.shields.io/github/stars/pankrashin/vim-rex-navigator?style=social) - Focus, move, resize, and close Vim windows and Rex panes with the same keys.
- [rex-runner.nvim](https://github.com/oligot/rex-runner.nvim) ![Stars](https://img.shields.io/github/stars/oligot/rex-runner.nvim?style=social) - Port of vim-tmux-runner: sends lines and commands to a scratch pane.
- [Rexel](https://github.com/dakra/rexel) ![Stars](https://img.shields.io/github/stars/dakra/rexel?style=social) - Emacs client for attaching to Rex sessions and managing terminals through Ghostel.
- [sidekick-rex.nvim](https://github.com/gonstoll/sidekick-rex.nvim) ![Stars](https://img.shields.io/github/stars/gonstoll/sidekick-rex.nvim?style=social) - Lets sidekick.nvim use Rex as its terminal multiplexer backend.
- [vim-dispatch-extras](https://github.com/trekdemo/vim-dispatch-extras) ![Stars](https://img.shields.io/github/stars/trekdemo/vim-dispatch-extras?style=social) - Rex strategy for [dispatch.vim](https://github.com/tpope/vim-dispatch) that runs `:Make` in a Rex block and loads its output into quickfix.
- [neopane](https://github.com/spiritledsoftware/neopane) ![Stars](https://img.shields.io/github/stars/spiritledsoftware/neopane?style=social) - Opens Neovim windows as native Rex panes sharing one editor process.
- [rex-nvim](https://github.com/AlbertoBarrago/rex-nvim) ![Stars](https://img.shields.io/github/stars/AlbertoBarrago/rex-nvim?style=social) - Opens files from Rex links or Finder in the project’s Neovim session inside Rex on macOS.
- [gvim](https://github.com/tbxark/gvim) ![Stars](https://img.shields.io/github/stars/tbxark/gvim?style=social) - Terminal editor that opens files and reviews diffs in a floating Rex window.
- [rex-scry](https://github.com/AlbertoBarrago/rex-scry) ![Stars](https://img.shields.io/github/stars/AlbertoBarrago/rex-scry?style=social) - Collects diagnostics from command output and opens the selected location in Neovim from the Rex command palette.
- [rex-types](https://github.com/jocades/rex-types) ![Stars](https://img.shields.io/github/stars/jocades/rex-types?style=social) - Adds Lua language server completions, type information, and hover documentation for the Rex Lua API.
- [rex-navigator](https://github.com/fdarian/rex-navigator) ![Stars](https://img.shields.io/github/stars/fdarian/rex-navigator?style=social) - Moves focus between Neovim splits and Rex panes with the same keys, including over SSH.
- [rex-im-select](https://github.com/nshcr/rex-im-select) ![Stars](https://img.shields.io/github/stars/nshcr/rex-im-select?style=social) - Switches your local input method when you change modes in Vim or Neovim over Rex.
- [Rex Tabs](https://github.com/jasperchan/vscode-rex-tabs) ![Stars](https://img.shields.io/github/stars/jasperchan/vscode-rex-tabs?style=social) - Unofficial VS Code extension that opens a Rex session's panes as VS Code terminals and lists its tabs in the status bar. ([demo](https://github.com/jasperchan/vscode-rex-tabs/blob/main/media/demo.gif))
- [rex-hop.nvim](https://github.com/lostcycle/rex-hop.nvim) ![Stars](https://img.shields.io/github/stars/lostcycle/rex-hop.nvim?style=social) - Moves between Neovim splits and Rex panes with Ctrl-h/j/k/l.
- [Vex Motions](https://github.com/d-daemon/vex-motions) ![Stars](https://img.shields.io/github/stars/d-daemon/vex-motions?style=social) - Teaches Vim motions in a floating Rex pane with daily Neovim exercises and a coach that flags inefficient keystrokes.
- [rex.nvim by floatdrop](https://github.com/floatdrop/rex.nvim) ![Stars](https://img.shields.io/github/stars/floatdrop/rex.nvim?style=social) - Opens Neovim splits and the project tree in native Rex panes.

## Code review

- [rexdiff](https://github.com/rednafi/rexdiff) ![Stars](https://img.shields.io/github/stars/rednafi/rexdiff?style=social) - Review what a coding agent changed without leaving Rex, like herdr-reviewr. ([demo](https://github.com/user-attachments/assets/d56af0f9-e1ff-422d-b0e7-0e5afe3320ae))
- [reviewr.nvim](https://github.com/paul-enz/reviewr.nvim) ![Stars](https://img.shields.io/github/stars/paul-enz/reviewr.nvim?style=social) - Review Git diffs in Neovim and send line comments to an agent in Rex. ([demo](https://github.com/paul-enz/reviewr.nvim/blob/main/assets/demo.gif))
- [tuicr](https://github.com/agavra/tuicr) ![Stars](https://img.shields.io/github/stars/agavra/tuicr?style=social) - Terminal diff reviewer with line comments, plus a skill to open it in Rex.
- [rexdiff by victorvf](https://github.com/victorvf/rexdiff) ![Stars](https://img.shields.io/github/stars/victorvf/rexdiff?style=social) - Live file tree and Git diffs in a pane, with staging and commits.
- [rexamine](https://github.com/segersniels/rexamine) ![Stars](https://img.shields.io/github/stars/segersniels/rexamine?style=social) - Review local changes or a GitHub PR and send line comments to your agent. ([demo](https://github.com/segersniels/rexamine/blob/main/assets/demo.gif))
- [rex.nvim](https://github.com/rawnly/rex.nvim) ![Stars](https://img.shields.io/github/stars/rawnly/rex.nvim?style=social) - Annotate code in Neovim and send comments to a coding agent in Rex. ([demo](https://github.com/user-attachments/assets/47bc945d-6377-4df5-80a6-93bd219fd1b6))
- [rex-relay.nvim](https://github.com/crierr/rex-relay.nvim) ![Stars](https://img.shields.io/github/stars/crierr/rex-relay.nvim?style=social) - Sends file:line references and review comments from Neovim to agents in Rex.
- [Annorex](https://github.com/devararishivian/annorex) ![Stars](https://img.shields.io/github/stars/devararishivian/annorex?style=social) - Annotates Claude Code, Pi, and OpenCode replies and files in a Rex pane and sends the notes back.
- [Rex Annotation](https://github.com/arrokh/rex-annotation) ![Stars](https://img.shields.io/github/stars/arrokh/rex-annotation?style=social) - Annotates agent replies in Neovim and inserts quoted feedback into the original conversation’s draft.
- [Plannotator TUI](https://github.com/plannotator/plannotator-tui#rex-annotate) - Reviews Git diffs and documents in Rex and sends annotations to a coding agent.
- [rex-info](https://github.com/AlbertoBarrago/rex-info) ![Stars](https://img.shields.io/github/stars/AlbertoBarrago/rex-info?style=social) - Shows changes, commits, pull request checks, and worktrees for the focused pane’s repository in a side panel.
- [rex-annotate](https://github.com/alecharmon/rex-annotate) ![Stars](https://img.shields.io/github/stars/alecharmon/rex-annotate?style=social) - Answers agent output line by line with yes, no, or a note, then pastes every answer back at once. ([demo](https://cap.so/s/ypt4jsdpmk0m7t9))
- [stet](https://github.com/majorgreys/stet) ![Stars](https://img.shields.io/github/stars/majorgreys/stet?style=social) - Typesets Markdown in a Rex pane and sends quotes and comments back to the coding agent.
- [rex-review](https://github.com/zachdaniel/rex-review) ![Stars](https://img.shields.io/github/stars/zachdaniel/rex-review?style=social) - Opens GitHub pull requests in a Rex pane and lets you ask Claude Code about selected lines.
- [rex-revdiff](https://github.com/mikhail-angelov/rex-revdiff) ![Stars](https://img.shields.io/github/stars/mikhail-angelov/rex-revdiff?style=social) - Reviews and annotates Git diffs in a floating Rex panel.
- [rex-forge](https://github.com/elricli/rex-forge) ![Stars](https://img.shields.io/github/stars/elricli/rex-forge?style=social) - Previews GitHub and GitLab issues, pull requests, merge requests, and diffs in a reusable split or floating pane using `gh` and `glab`.
- [plannotator-rex-browser](https://gist.github.com/iliferov/bd6e55a4ee3c48ad4ac0bd5f8e130f2f) - Opens Plannotator reviews beside your coding agent in a Rex split using terminal-browser.
- [ReviewBot](https://github.com/mysticcoders/reviewbot) ![Stars](https://img.shields.io/github/stars/mysticcoders/reviewbot?style=social) - Terminal UI for pull request queues that checks a PR out into a worktree and starts a review agent in a new Rex tab.
- [rex-review](https://github.com/mysticcoders/claude-skills-shared/tree/main/skills/rex-review) - Claude Code skill that opens a Rex split with Codex or Claude as a reviewer and loops review and fixes until no important findings remain.
- [Rex Sidebars](https://github.com/tchcd/rex-sidebars) ![Stars](https://img.shields.io/github/stars/tchcd/rex-sidebars?style=social) - File tree on the left and the branch, its GitHub PR or GitLab MR, and commits on the right, as two read-only sidebars (rexplore and rexrepo).
- [doodlebug](https://github.com/NMitchem/doodlebug) ![Stars](https://img.shields.io/github/stars/NMitchem/doodlebug?style=social) - Marks up screenshots in a Rex pane and pastes the notes into the coding agent beside it.
- [rexiew](https://github.com/babarot/rexiew) ![Stars](https://img.shields.io/github/stars/babarot/rexiew?style=social) - Shows a live Git diff beside a coding agent in Rex and pastes line comments into its pane.
- [rex-reviewer](https://github.com/captjt/rex-reviewer) ![Stars](https://img.shields.io/github/stars/captjt/rex-reviewer?style=social) - Runs GitHub pull request reviews in Rex and uses a separate agent to verify each finding.

## Pickers and navigation

- [Pane Switcher for Rex](https://github.com/Kristijan/pane-switcher-for-rex) ![Stars](https://img.shields.io/github/stars/Kristijan/pane-switcher-for-rex?style=social) - Native macOS picker that searches panes across local and remote hosts.
- [rex-opener](https://github.com/shaheislam/rex-opener) ![Stars](https://img.shields.io/github/stars/shaheislam/rex-opener?style=social) - Open URLs and file paths from terminal output with configurable keybindings. ([demo](https://github.com/shaheislam/rex-opener/blob/main/assets/demo.gif))
- [Tab Numbers for Rex](https://github.com/manishprivet/.dotfiles/tree/main/.config/rex/extensions/tab-numbers) - Numbers tab titles to match indexed keyboard shortcuts on macOS.
- [rex-worktrunk](https://github.com/haxybaxy/rex-worktrunk) ![Stars](https://img.shields.io/github/stars/haxybaxy/rex-worktrunk?style=social) - Fzf pickers for Git worktrees through worktrunk, with a session per worktree.
- [sshpick](https://github.com/calvindotnow/sshpick) ![Stars](https://img.shields.io/github/stars/calvindotnow/sshpick?style=social) - Floating SSH host picker that opens connections in named tabs.
- [Rex Worktrees](https://github.com/samuelho-dev/rex-worktrees) ![Stars](https://img.shields.io/github/stars/samuelho-dev/rex-worktrees?style=social) - Picker for Git worktrees and Jujutsu workspaces in Rex sessions.
- [Rex copy-mode](https://github.com/CJNE/rex-copy-mode) ![Stars](https://img.shields.io/github/stars/CJNE/rex-copy-mode?style=social) - Opens scrollback in a Neovim overlay for keyboard search and copying.
- [rex-open](https://github.com/HaydenMeloche/rex-open) ![Stars](https://img.shields.io/github/stars/HaydenMeloche/rex-open?style=social) - Picks files, links, commands, and SQL from pane output to open or copy.
- [rex-fzf-url](https://github.com/devert/rex-fzf-url) ![Stars](https://img.shields.io/github/stars/devert/rex-fzf-url?style=social) - Floating fzf picker for opening or copying URLs from pane scrollback.
- [rex-fingers](https://github.com/xeind/rex-fingers) ![Stars](https://img.shields.io/github/stars/xeind/rex-fingers?style=social) - Letter hints to copy paths, URLs, and hashes from a pane, like tmux-fingers.
- [fzf-rex](https://github.com/tru2dagame/fzf-rex) ![Stars](https://img.shields.io/github/stars/tru2dagame/fzf-rex?style=social) - Runs fzf in a native Rex popup, with tmux support and inline fallback. ([demo](https://github.com/tru2dagame/fzf-rex/blob/main/docs/assets/fzf-rex-demo.gif))
- [rex-file-picker](https://github.com/daehyeok/rex-file-picker) ![Stars](https://img.shields.io/github/stars/daehyeok/rex-file-picker?style=social) - Floating fzf file and directory picker with previews for local and remote panes. ([demo](https://github.com/daehyeok/rex-file-picker/blob/main/docs/demo.gif))
- [rex-fzf-links](https://github.com/daehyeok/rex-fzf-links) ![Stars](https://img.shields.io/github/stars/daehyeok/rex-fzf-links?style=social) - Floating fzf picker for URLs, files, and custom patterns with context previews on macOS. ([demo](https://github.com/daehyeok/rex-fzf-links/blob/main/docs/demo.gif))
- [rex-hints](https://github.com/jmayaalv/rex-hints) ![Stars](https://img.shields.io/github/stars/jmayaalv/rex-hints?style=social) - Adds keyboard hints to copy, open, edit, or jump to text in a pane.
- [rex-thumbs](https://github.com/chaosteil/rex-thumbs) ![Stars](https://img.shields.io/github/stars/chaosteil/rex-thumbs?style=social) - Copies or pastes paths, URLs, and hashes from a pane using letter hints.
- [RexJump for VibeIsland](https://github.com/mvdevries/rexjump-for-vibeisland) ![Stars](https://img.shields.io/github/stars/mvdevries/rexjump-for-vibeisland?style=social) - Jumps from Vibe Island sessions to their exact Rex panes on macOS.
- [zop](https://github.com/theherk/zop) ![Stars](https://img.shields.io/github/stars/theherk/zop?style=social) - Supplies a Rex project picker with repositories and directories ranked by zoxide.
- [rex-grapple](https://github.com/PrayagS/rex-grapple) ![Stars](https://img.shields.io/github/stars/PrayagS/rex-grapple?style=social) - Searches text across visible Rex panes and lets you select matches with hints or two-character jumps.
- [rex-extrakto](https://github.com/iloveitaly/rex-extrakto) ![Stars](https://img.shields.io/github/stars/iloveitaly/rex-extrakto?style=social) - Floating fzf extractor for URLs, OSC 8 links, paths, words, and lines, inspired by extrakto.
- [Rex tab switcher](https://github.com/iloveitaly/dotfiles/blob/master/.config/rex/plugins/tab_switcher.lua) - Switches between panes across local and remote hosts using the command palette or an fzf picker.
- [rex-open-in](https://github.com/alexeyco/rex-open-in) ![Stars](https://img.shields.io/github/stars/alexeyco/rex-open-in?style=social) - Opens the focused terminal's current directory in an editor selected from Rex's picker.
- [rexjump](https://github.com/victorvf/rexjump) ![Stars](https://img.shields.io/github/stars/victorvf/rexjump?style=social) - Fuzzy session and pane picker with a live preview of the highlighted pane.
- [tab_alternate](https://github.com/jspiro/rex-plugins/tree/main/plugins/tab_alternate) - Makes Ctrl+Tab switch between your two most recent tabs, across sessions and in remote sessions.
- [rex-quick-open](https://github.com/jeremyhiggs/rex-quick-open) ![Stars](https://img.shields.io/github/stars/jeremyhiggs/rex-quick-open?style=social) - Native command-palette file finder for local and remote Git worktrees, with read-only previews and macOS Finder reveal. ([demo](https://github.com/jeremyhiggs/rex-quick-open/blob/main/docs/assets/quick-open-demo.mp4))
- [rex-quickselect](https://github.com/fuchami/rex-quickselect) ![Stars](https://img.shields.io/github/stars/fuchami/rex-quickselect?style=social) - Pick URLs, paths, Git SHAs, IPs, UUIDs, and numbers from the focused pane with a picker and copy or open them, like WezTerm's Quick Select. ([demo](https://github.com/fuchami/rex-quickselect/blob/main/assets/demo.gif))
- [pane_picker](https://github.com/rin2yh/rex-plugins/tree/main/lua/pane_picker#readme) - Uses fzf to jump to a pane in any Rex session or tab.
- [rex-ssh](https://github.com/hellolib/rex-ssh) ![Stars](https://img.shields.io/github/stars/hellolib/rex-ssh?style=social) - SSH connection manager with a searchable host panel, managed OpenSSH config, keyring-backed credentials, and one-key connections.
- [rex-files](https://github.com/kelvin-lc/rex-files) ![Stars](https://img.shields.io/github/stars/kelvin-lc/rex-files?style=social) - Live file tree sidebar that tracks your shell's working directory and opens files through Rex's native picker. ([demo](https://github.com/kelvin-lc/rex-files/blob/main/docs/demo.gif))
- [rex-window-picker](https://github.com/KalleChen/rex-window-picker) ![Stars](https://img.shields.io/github/stars/KalleChen/rex-window-picker?style=social) - Searches tabs across sessions, listing each tab once, with an optional fzf picker, Vim keys, and pane previews. ([demo](https://github.com/KalleChen/rex-window-picker/blob/main/docs/fzf-picker.gif))
- [rex-explorer](https://github.com/bingryan/rex-explorer) ![Stars](https://img.shields.io/github/stars/bingryan/rex-explorer?style=social) - Sidebar for switching Rex sessions and browsing projects, agents, files, and Git changes.
- [rex-browser](https://github.com/weirdo-adam/rex-browser) ![Stars](https://img.shields.io/github/stars/weirdo-adam/rex-browser?style=social) - Opens the current directory in a Rex file browser pane and reveals local files in Finder.
- [rexide](https://github.com/alexrlocke/rexide) ![Stars](https://img.shields.io/github/stars/alexrlocke/rexide?style=social) - Fuzzy file picker that opens files in editors or sends paths to shells and coding agents.

## Previews and media

- [krd](https://github.com/zzjcool/krd) ![Stars](https://img.shields.io/github/stars/zzjcool/krd?style=social) - Shows and controls a macOS desktop in a Rex pane over SSH with Kitty graphics.
- [tkmp](https://github.com/tfcace/tkmp) ![Stars](https://img.shields.io/github/stars/tfcace/tkmp?style=social) - Live Markdown and Mermaid previews in a pane through Kitty graphics.
- [md-viewer](https://github.com/good-banana/rexworks/tree/main/md-viewer) - Renders Markdown in a Rex pane with links, search, and live updates.
- [rexshow](https://github.com/wcwung/rexshow) ![Stars](https://img.shields.io/github/stars/wcwung/rexshow?style=social) - Shows screenshots and screen recordings beside your coding agents.
- [rex-canvas](https://github.com/AlbertoBarrago/rex-canvas) ![Stars](https://img.shields.io/github/stars/AlbertoBarrago/rex-canvas?style=social) - Watches a PNG and shows updates in a pane beside the agent.
- [rex-typst](https://github.com/CiaranMcDonnell/rex-typst) ![Stars](https://img.shields.io/github/stars/CiaranMcDonnell/rex-typst?style=social) - Live Typst preview in a Rex pane, including unsaved Neovim buffers.
- [scrcpyt](https://github.com/leset0ng/scrcpyt) ![Stars](https://img.shields.io/github/stars/leset0ng/scrcpyt?style=social) - Mirrors and controls Android devices in Rex through scrcpy and Kitty graphics.
- [rex-sim](https://github.com/wobsoriano/rex-sim) ![Stars](https://img.shields.io/github/stars/wobsoriano/rex-sim?style=social) - Shows and controls iOS simulators and Android emulators in panes on macOS.
- [rex-md-viewer](https://github.com/zztkm/rex-md-viewer) ![Stars](https://img.shields.io/github/stars/zztkm/rex-md-viewer?style=social) - Previews Markdown in a reusable Rex split pane with live updates.
- [Leaf](https://github.com/DeepanshuMishraa/leaf) ![Stars](https://img.shields.io/github/stars/DeepanshuMishraa/leaf?style=social) - Reads documents and reviews diffs in Rex, with selections sent to coding agents.
- [mddog](https://github.com/qu8n/mddog) ![Stars](https://img.shields.io/github/stars/qu8n/mddog?style=social) - Renders Markdown with images, diagrams, and live reload in Rex on macOS.
- [rexsim](https://github.com/krozniata/rexsim) ![Stars](https://img.shields.io/github/stars/krozniata/rexsim?style=social) - Lets coding agents open iOS simulators and Android emulators in a pane beside them. ([demo](https://github.com/krozniata/rexsim/blob/main/docs/demo.gif))
- [Peek](https://github.com/terryops/peek) ![Stars](https://img.shields.io/github/stars/terryops/peek?style=social) - Shows agent files in floating macOS preview cards with shortcuts back to the originating Rex pane.
- [rex-docx](https://github.com/silverlila/rex-docx) ![Stars](https://img.shields.io/github/stars/silverlila/rex-docx?style=social) - Previews Word documents in a Rex pane as a coding agent edits them.
- [rextex](https://github.com/shinmohuang/rextex) ![Stars](https://img.shields.io/github/stars/shinmohuang/rextex?style=social) - Draws LaTeX formulas as typeset math in place over their source in a pane. ([demo](https://github.com/shinmohuang/rextex/blob/main/assets/demo.gif))
- [rdxt](https://github.com/travelingflwr/rex-doc) ![Stars](https://img.shields.io/github/stars/travelingflwr/rex-doc?style=social) - Reads and edits Markdown and Dok files as real text, with links between documents, figures, and Cmd-click to open.
- [rexweb](https://github.com/acoyfellow/rexweb) ![Stars](https://img.shields.io/github/stars/acoyfellow/rexweb?style=social) - WebKit browser panes beside your terminals that you and coding agents can script from the CLI.
- [rex-native-sim](https://github.com/aalexlin/rex-native-sim) ![Stars](https://img.shields.io/github/stars/aalexlin/rex-native-sim?style=social) - Control Xcode simulators in a Rex pane from your Mac, iPhone, or iPad.
- [wldk](https://github.com/lebr0nli/wldk) ![Stars](https://img.shields.io/github/stars/lebr0nli/wldk?style=social) - Displays Wayland apps in a Rex pane with mouse and keyboard input over SSH.
- [Rexbox by ugurcancaykara](https://github.com/ugurcancaykara/rexbox) ![Stars](https://img.shields.io/github/stars/ugurcancaykara/rexbox?style=social) - Turns local music folders into playlists you can control from Rex on macOS.
- [Loupe for Rex](https://github.com/tyler-johnson/loupe-for-rex) ![Stars](https://img.shields.io/github/stars/tyler-johnson/loupe-for-rex?style=social) - Previews local and remote files and sends file paths back to a selected Rex pane.
- [rexamp](https://github.com/DEADBA5E/rexamp) ![Stars](https://img.shields.io/github/stars/DEADBA5E/rexamp?style=social) - Plays tracks in Rex with interactive waveforms and a library you can sort by BPM or key.
- [skink](https://github.com/mattrobenolt/skink#rex-integration) - Renders Markdown with inline images and lets Rex reopen the current file after a restart.
- [file-viewer](https://github.com/smarzban/file-viewer#rex-terminal) - Previews code, Markdown, and Git diffs in a Rex split with a searchable file tree.
- [revyl-rex](https://github.com/RevylAI/revyl-rex) ![Stars](https://img.shields.io/github/stars/RevylAI/revyl-rex?style=social) - Revyl cloud iPhones, Android devices and cloud Macs, live and touchable in a Rex pane beside your agent.
- [rex-preview](https://github.com/kyungkoo/rex-preview) ![Stars](https://img.shields.io/github/stars/kyungkoo/rex-preview?style=social) - Previews Mermaid diagrams and local image files from Claude Code, Codex, and agy answers in a pane beside them on macOS.
- [RexPhone](https://github.com/lusor-ai/rexphone) ![Stars](https://img.shields.io/github/stars/lusor-ai/rexphone?style=social) - Control a local Android phone or emulator in a Rex pane, or watch a Lusor Cloud session.
- [RexStage](https://github.com/wuyuxiangX/rexstage) ![Stars](https://img.shields.io/github/stars/wuyuxiangX/rexstage?style=social) - Native macOS preview workspace beside Rex for localhost, Markdown, Mermaid, PDFs, before/after image diffs, video frames, and Tailscale mobile viewing. ([demo](https://github.com/wuyuxiangX/rexstage/blob/main/docs/hero.png))
- [rexmd](https://github.com/jesusoterogomez/rexmd) ![Stars](https://img.shields.io/github/stars/jesusoterogomez/rexmd?style=social) - Markdown viewer that opens beside your pane on Cmd+click and follows your Rex theme.
- [unyap](https://github.com/NMitchem/unyap) ![Stars](https://img.shields.io/github/stars/NMitchem/unyap?style=social) - Draws a long Markdown file as a small clickable page and explains each part in plain words through Claude Code.
- [teletext](https://github.com/babarot/teletext) ![Stars](https://img.shields.io/github/stars/babarot/teletext?style=social) - Renders Markdown with inline diagrams and uses `rex open` for web links.

## Themes and appearance

- [rex-nobeta-icon](https://github.com/Stanzilla/rex-nobeta-icon) ![Stars](https://img.shields.io/github/stars/Stanzilla/rex-nobeta-icon?style=social) - Replaces the beta app icon with the plain one; re-run after each update.
- [rex-themes](https://github.com/AlbertoBarrago/rex-themes) ![Stars](https://img.shields.io/github/stars/AlbertoBarrago/rex-themes?style=social) - Theme library and CLI for previewing and importing Rex themes.
- [rex-theme-importer](https://github.com/alexrlocke/rex-theme-importer) ![Stars](https://img.shields.io/github/stars/alexrlocke/rex-theme-importer?style=social) - Fzf picker for previewing Ghostty themes and importing them into Rex.
- [rexeme](https://github.com/DeepanshuMishraa/rexeme) ![Stars](https://img.shields.io/github/stars/DeepanshuMishraa/rexeme?style=social) - Applies Rex's theme to 52 editors, terminals, and CLI tools on macOS.
- [rex-statusline](https://github.com/kenbanks-peng/rex-statusline) ![Stars](https://img.shields.io/github/stars/kenbanks-peng/rex-statusline?style=social) - Oh My Posh status line shared by Rex terminal splits.
- [Catppuccin for Rex](https://github.com/Yahddyyp/rex) ![Stars](https://img.shields.io/github/stars/Yahddyyp/rex?style=social) - Provides all four Catppuccin palettes as importable Rex themes.
- [rexbones.nvim](https://github.com/zchrysaylor/rexbones.nvim) ![Stars](https://img.shields.io/github/stars/zchrysaylor/rexbones.nvim?style=social) - Neovim colorschemes based on Rex palettes with optional theme syncing on macOS.
- [Gallery Zero](https://github.com/BigCactusLabs/gallery-zero) ![Stars](https://img.shields.io/github/stars/BigCactusLabs/gallery-zero?style=social) - Fifty-six color themes after eight painters, with a floating Lua picker and `g0` CLI for per-pane, per-tab, and per-session themes.
- [HexRex](https://github.com/d-daemon/HexRex) ![Stars](https://img.shields.io/github/stars/d-daemon/HexRex?style=social) - Previews color themes across the current Rex tab’s panes on macOS and includes a theme editor.
- [CutiePro for Rex](https://github.com/ryanjayleyva/cutiepro.nvim/blob/main/extras/rex/cutiepro) - Importable dark pastel theme matching the CutiePro colorscheme for Neovim.

## Workflow utilities

- [rex-image-paste](https://github.com/pablasso/rex-image-paste) ![Stars](https://img.shields.io/github/stars/pablasso/rex-image-paste?style=social) - Paste images into remote hosts with `Cmd+Shift+V`.
- [logi-rex](https://github.com/aruniverse/logi-rex) ![Stars](https://img.shields.io/github/stars/aruniverse/logi-rex?style=social) - Maps Logitech controls to Rex tabs, panes, and sessions.
- [RAFT](https://github.com/theboxer/raft) ![Stars](https://img.shields.io/github/stars/theboxer/raft?style=social) - Nine floating terminal slots per session, tab, or pane.
- [Courier](https://github.com/abhi-reducto/courier) ![Stars](https://img.shields.io/github/stars/abhi-reducto/courier?style=social) - Menu bar app for macOS that sends files over SSH and pastes their remote paths.
- [Rex Floaters](https://github.com/enkelm/rex-floaters) ![Stars](https://img.shields.io/github/stars/enkelm/rex-floaters?style=social) - Reusable floating terminals for tools such as LazyGit and btop.
- [rex8s](https://github.com/vitalbh/rex8s) ![Stars](https://img.shields.io/github/stars/vitalbh/rex8s?style=social) - Kubernetes toolkit with cluster panes, log splits, and rollout status.
- [heypad](https://github.com/travelingflwr/heypad) ![Stars](https://img.shields.io/github/stars/travelingflwr/heypad?style=social) - HEY email client rendered in Rex panes.
- [RexDeck](https://github.com/Mathews-Tom/RexDeck) ![Stars](https://img.shields.io/github/stars/Mathews-Tom/RexDeck?style=social) - Opt-in integrations for terminal tools and API views in native panes.
- [Herdrex](https://github.com/elonnzhang/Herdrex) ![Stars](https://img.shields.io/github/stars/elonnzhang/Herdrex?style=social) - Serves a Herdr server as a Rex host, so Rex.app can drive Herdr's panes. ([demo](https://github.com/elonnzhang/Herdrex/blob/main/imgs/herdrex-in-rex.png))
- [Pulse for Rex](https://github.com/fatwang2/Pulse/tree/main/rex) - Shows stock and crypto watchlists with price charts in a Rex pane.
- [smart-title-rex](https://github.com/TaterDoge/smart-title-rex) ![Stars](https://img.shields.io/github/stars/TaterDoge/smart-title-rex?style=social) - Renames tabs from the focused terminal's recent output, using an OpenAI-compatible model. ([demo](https://github.com/TaterDoge/smart-title-rex/blob/main/docs/demo.gif))
- [nu-rex-integration](https://github.com/fdncred/nu-rex-integration) ![Stars](https://img.shields.io/github/stars/fdncred/nu-rex-integration?style=social) - Connects Nushell tables and hooks to Rex pickers, pane status, layouts, and remote commands.
- [My Rex Plugins](https://github.com/alessaba/rex_plugins) ![Stars](https://img.shields.io/github/stars/alessaba/rex_plugins?style=social) - Lua plugins for Docker shells, shell history, layouts, Python environments, and serial connections.
- [Milo](https://github.com/mcc0x/milo) ![Stars](https://img.shields.io/github/stars/mcc0x/milo?style=social) - Shows a file tree, Git history, and diffs in Rex panes with per-project layouts.
- [ha-rex-server](https://github.com/aranw/ha-rex-server) ![Stars](https://img.shields.io/github/stars/aranw/ha-rex-server?style=social) - Runs a Rex terminal server on a Home Assistant machine.
- [notirex](https://github.com/omenlog/notirex) ![Stars](https://img.shields.io/github/stars/omenlog/notirex?style=social) - Shows native macOS notifications from Rex custom actions without taking keyboard focus.
- [tman](https://github.com/kkukshtel/tman) ![Stars](https://img.shields.io/github/stars/kkukshtel/tman?style=social) - Runs tasks from VS Code `tasks.json` files in floating Rex panes.
- [jira-rex](https://github.com/snurre/jira-rex) ![Stars](https://img.shields.io/github/stars/snurre/jira-rex?style=social) - Opens Jira boards and backlogs in a floating Rex window for browsing and editing tickets.
- [rex-auto-title](https://github.com/ziyics/rex-auto-title) ![Stars](https://img.shields.io/github/stars/ziyics/rex-auto-title?style=social) - Names tabs from their folder, Git branch, and coding agent topic, without an LLM.
- [rex-herdr-keybinding](https://github.com/kvoon3/rex-herdr-keybinding) ![Stars](https://img.shields.io/github/stars/kvoon3/rex-herdr-keybinding?style=social) - Use [Herdr Keybinding](https://herdr.dev/tui/docs/keyboard/) in Rex.
- [rexbox](https://github.com/acoyfellow/rexbox) ![Stars](https://img.shields.io/github/stars/acoyfellow/rexbox?style=social) - Linux boxes in Docker or on Cloudflare, with their shells, previews, and VS Code in Rex panes.
- [rexpresence](https://github.com/Luqueee/rexpresence) ![Stars](https://img.shields.io/github/stars/Luqueee/rexpresence?style=social) - Discord Rich Presence for Rex, with pause and per-group privacy controls.
- [rex-obsidian](https://github.com/sudovinh/rex-obsidian) ![Stars](https://img.shields.io/github/stars/sudovinh/rex-obsidian?style=social) - Captures notes and tasks into an Obsidian vault and creates, finds, and opens notes from the command palette. ([demo](https://github.com/sudovinh/rex-obsidian/blob/main/assets/demo.gif))
- [Rex shell copy plugins](https://github.com/iloveitaly/dotfiles/tree/master/.config/rex/plugins) - Copy the last command and its output, the current shell input, or the pane’s working directory to the macOS clipboard.
- [rex-presets](https://github.com/nicolaair/rex-presets) ![Stars](https://img.shields.io/github/stars/nicolaair/rex-presets?style=social) - Adds configurable shortcuts to open adjacent tabs, find panes needing attention, and launch agents in Git worktrees.
- [rex-shell-progress](https://github.com/bayoudhi/rex-shell-progress) ![Stars](https://img.shields.io/github/stars/bayoudhi/rex-shell-progress?style=social) - Shows progress and exit status for slow commands on Rex tabs in zsh, bash, and fish.
- [DualRex](https://github.com/tjsousa/dualrex) ![Stars](https://img.shields.io/github/stars/tjsousa/dualrex?style=social) - Menu bar app for macOS that maps game controller buttons to Rex actions such as switching tabs and splitting panes.
- [Quote Selection into Prompt](https://github.com/liby/dotfiles/tree/main/dot_config/rex) - Inserts selected terminal text into the current prompt as a Markdown quote.
- [hark](https://github.com/superagents-lab/hark-tui#rex) - Adds Rex command palette actions for live, on-device meeting transcription on macOS.
- [rex-windows7](https://github.com/blanboom/rex-windows7) ![Stars](https://img.shields.io/github/stars/blanboom/rex-windows7?style=social) - Patches your copy of the Rex Windows preview to run on 64-bit Windows 7 SP1.
- [Rex Floax](https://github.com/Yahddyyp/rex-floax) ![Stars](https://img.shields.io/github/stars/Yahddyyp/rex-floax?style=social) - Toggles a floating shell in each Rex tab and keeps it running while hidden.
- [slack-rex](https://github.com/kvkenyon/slack-rex) ![Stars](https://img.shields.io/github/stars/kvkenyon/slack-rex?style=social) - Shows Slack unread counts in the Rex session bar and lets you reply from any pane.
- [trusted-rex](https://github.com/lorasis-security/trusted-rex) ![Stars](https://img.shields.io/github/stars/lorasis-security/trusted-rex?style=social) - Runs a local Intel TDX quote check on a Linux VM and shows the result in a Rex pane.
- [ha-rex](https://github.com/dimitrieh/ha-rex) ![Stars](https://img.shields.io/github/stars/dimitrieh/ha-rex?style=social) - Runs a Rex server in Home Assistant with Tailscale access and the `ha` CLI.
- [things.rex](https://github.com/nikbrunner/things.rex) ![Stars](https://img.shields.io/github/stars/nikbrunner/things.rex?style=social) - Lets you manage Things 3 to-dos in a Rex popup or pane on macOS.
- [rex-top](https://github.com/anubop/rex-top) ![Stars](https://img.shields.io/github/stars/anubop/rex-top?style=social) - Shows CPU, memory, GPU, disk, and network usage across Rex hosts in one pane.
- [rex-mail](https://github.com/JonnyWalker81/rex-mail) ![Stars](https://img.shields.io/github/stars/JonnyWalker81/rex-mail?style=social) - Lets you read, organize, and send email across multiple accounts in a Rex block.
- [aw-watcher-rex](https://github.com/waynehoover/aw-watcher-rex) ![Stars](https://img.shields.io/github/stars/waynehoover/aw-watcher-rex?style=social) - ActivityWatch watcher that records time per session and per program running in the focused pane, such as a shell, Claude Code, or Codex.
- [twig](https://github.com/qwe638853/twig) ![Stars](https://img.shields.io/github/stars/qwe638853/twig?style=social) - Shows the project's files beside the terminal with Git status and line counts, and opens files, diffs, Markdown, and images in a read-only viewer. ([demo](https://github.com/qwe638853/twig/blob/main/docs/img/demo.gif))
- [java-dev-rex-plugins](https://github.com/dimasorik/java-dev-rex-plugins) ![Stars](https://img.shields.io/github/stars/dimasorik/java-dev-rex-plugins?style=social) - Builds Maven projects, manages Docker images, Compose files and containers, and jumps to any tab.
- [rex-git-autofetch](https://github.com/thepante/rex-git-autofetch) ![Stars](https://img.shields.io/github/stars/thepante/rex-git-autofetch?style=social) - Fetches the Git repositories open in your Rex panes, so branch status reflects the remote without manually running a fetch.
- [rex-client-settings](https://github.com/georgeharker/rex-client-settings) ![Stars](https://img.shields.io/github/stars/georgeharker/rex-client-settings?style=social) - Saves Rex app settings to a JSON file and restores them on another Mac through the app's own setting actions.
- [rex-tabby](https://github.com/georgeharker/rex-tabby) ![Stars](https://img.shields.io/github/stars/georgeharker/rex-tabby?style=social) - Opens new tabs right after the current one and opens a picked session in a new app window.
- [whydisk](https://github.com/NMitchem/whydisk) ![Stars](https://img.shields.io/github/stars/NMitchem/whydisk?style=social) - Charts what fills a Mac's disk, what grew, and what could be deleted.
- [wiplash](https://github.com/NMitchem/wiplash) ![Stars](https://img.shields.io/github/stars/NMitchem/wiplash?style=social) - Charts uncommitted, unpushed, and unreleased changes across your Claude Code projects.
- [crickets](https://github.com/NMitchem/crickets) ![Stars](https://img.shields.io/github/stars/NMitchem/crickets?style=social) - Charts visits, stars, and downloads of your open source projects beside your launch posts.
- [rex-bottle](https://github.com/indaco/rex-bottle) ![Stars](https://img.shields.io/github/stars/indaco/rex-bottle?style=social) - Leaves one-line notes that open when an agent finishes, you return to a folder, or a port opens, with your own presets.
- [rex-snippets](https://github.com/hellolib/rex-snippets) ![Stars](https://img.shields.io/github/stars/hellolib/rex-snippets?style=social) - Snippet manager that saves reusable commands and inserts or runs them in the focused terminal.
- [rex-gpu](https://github.com/superjackche/rex-gpu) ![Stars](https://img.shields.io/github/stars/superjackche/rex-gpu?style=social) - Live NVIDIA GPU, per-GPU process, and unified vLLM/SGLang/1CatRT inference telemetry HUD with 60 FPS Kitty Graphics charts.
- [ReMynd](https://remyndai.com/cli/) - Lets Claude Code or Codex in a Rex pane find earlier error messages in your Mac’s recorded screen history.
- [tsk](https://github.com/smarzban/tsk#add-to-rex) - Opens a shared task board beside the focused Rex pane and captures a new task with a keyboard shortcut.
- [rex-extensions](https://github.com/luongnv89/rex-extensions) ![Stars](https://img.shields.io/github/stars/luongnv89/rex-extensions?style=social) - Adds GitHub and GitLab panels, Claude Code usage stats, tab labels, and themes to Rex.
- [Rex Tutor](https://github.com/jaipandya/rex-tutor) ![Stars](https://img.shields.io/github/stars/jaipandya/rex-tutor?style=social) - Teaches Rex shortcuts and commands in a floating pane that checks your progress.
- [rex-terminal-suggestions](https://github.com/ziishaned/rex-terminal-suggestions) ![Stars](https://img.shields.io/github/stars/ziishaned/rex-terminal-suggestions?style=social) - Shows command suggestions and zsh alias expansions as you type in a Rex tab.
- [rex-telemetry](https://github.com/last9/rex-telemetry) ![Stars](https://img.shields.io/github/stars/last9/rex-telemetry?style=social) - Displays traces, logs, and profiles in Rex and shares selected spans with an agent in another pane.

## Frameworks

- [LazyRex](https://github.com/lazy-rex/LazyRex) ![Stars](https://img.shields.io/github/stars/lazy-rex/LazyRex?style=social) - Plugin hub with versioned plugins, dependencies, and cross-server messaging.
- [Amber](https://github.com/rawnly/amber) ![Stars](https://img.shields.io/github/stars/rawnly/amber?style=social) - Lua plugin manager with versions and a lockfile, formerly Rex Plugin Manager.
- [rexuikit](https://github.com/dphaener/rexuikit) ![Stars](https://img.shields.io/github/stars/dphaener/rexuikit?style=social) - Go toolkit for building Rex UIs: floating layers, splits, forms, and dialogs.
- [rexui](https://github.com/Akzestia/rexui) ![Stars](https://img.shields.io/github/stars/Akzestia/rexui?style=social) - UI library for Rex with a macOS app and bundled designs.
- [rexdk](https://github.com/alpha-og/rexdk) ![Stars](https://img.shields.io/github/stars/alpha-og/rexdk?style=social) - Rust SDK with typed bindings and lifecycle management for building Rex clients.
- [lazy.rex](https://github.com/TaterDoge/lazy.rex) ![Stars](https://img.shields.io/github/stars/TaterDoge/lazy.rex?style=social) - Lazy.nvim-style plugin manager for Rex with declarative specs and self-install on first startup.
- [ratresume](https://github.com/orhun/ratresume) ![Stars](https://img.shields.io/github/stars/orhun/ratresume?style=social) - Lets Rust programs report their resume commands to Rex using OSC 7577.
- [atlantis-ui](https://github.com/undefinedopcode/atlantis-ui) ![Stars](https://img.shields.io/github/stars/undefinedopcode/atlantis-ui?style=social) - Lua toolkit for drawing interactive widgets in Rex panes with Kitty graphics.
- [clutch.rex](https://github.com/kevinswiber/clutch.rex) ![Stars](https://img.shields.io/github/stars/kevinswiber/clutch.rex?style=social) - Lua plugin manager that loads Rex plugins on demand and pins versions in a lockfile.
- [rex_pack](https://github.com/rin2yh/rex-plugins/tree/main/lua/rex_pack#readme) - Loads Lua plugins from Git and can check out only the folders you need.
- [rex-rs](https://github.com/captjt/rex-rs) ![Stars](https://img.shields.io/github/stars/captjt/rex-rs?style=social) - Rust client library on crates.io with typed methods and events, terminal output streams, file transfers, and TCP tunnels.
- [RexKit](https://github.com/ZBGC/rexkit) ![Stars](https://img.shields.io/github/stars/ZBGC/rexkit?style=social) - Lua kit and command-line tool for building Rex blocks with pictures, live data, sound and agent status.

## Fun

- [rex-orbit](https://github.com/benhid/rex-orbit) ![Stars](https://img.shields.io/github/stars/benhid/rex-orbit?style=social) - Your Claude Code agents as pixel bots orbiting a dinosaur. ([demo](https://github.com/benhid/rex-orbit/blob/main/assets/demo-light.png))
- [pokemon-rex](https://github.com/anthonymq/pokemon-rex) ![Stars](https://img.shields.io/github/stars/anthonymq/pokemon-rex?style=social) - Pokedex sidebar that gives coding agents Pokemon partners and rewards completed tasks with XP.
- [Buddr](https://github.com/jsyrovy/buddr) ![Stars](https://img.shields.io/github/stars/jsyrovy/buddr?style=social) - Animates a pixel-art desktop pet on macOS to show agent status across local and remote Rex hosts.
- [rexmate](https://github.com/itzDJ/rexmate) ![Stars](https://img.shields.io/github/stars/itzDJ/rexmate?style=social) - Turns 64 Rex panes into a clickable chessboard for two players.
- [rex-pixels](https://github.com/rjayasin/rex-pixels) ![Stars](https://img.shields.io/github/stars/rjayasin/rex-pixels?style=social) - Draws images on macOS using one Rex pane per pixel.
- [rexsurfer](https://github.com/grahamc/rex-shellway-surfer) ![Stars](https://img.shields.io/github/stars/grahamc/rex-shellway-surfer?style=social) - Opens a self-playing runner game beside a busy Rex pane.
- [rexcube](https://github.com/rjayasin/rex-cube) ![Stars](https://img.shields.io/github/stars/rjayasin/rex-cube?style=social) - Arranges live Rex terminals on a Rubik's Cube you can turn, scramble, and solve.
- [screensaver.rex](https://github.com/kevinswiber/screensaver.rex) ![Stars](https://img.shields.io/github/stars/kevinswiber/screensaver.rex?style=social) - Plays built-in or custom screensavers in floating Rex panes when you go idle.
- [rex-chess](https://github.com/CiaranMcDonnell/rex-chess) ![Stars](https://img.shields.io/github/stars/CiaranMcDonnell/rex-chess?style=social) - Play chess against a friend or Stockfish in a single Rex pane.

## Official resources

- [Rex](https://www.superlogical.com/rex) - Product page.
- [Documentation](https://www.superlogical.com/rex/docs) - Lua config, keybindings, CLI, and the server API.

## Contributing

Additions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
