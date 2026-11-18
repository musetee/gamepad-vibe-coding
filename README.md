# 🎮 gamepad-vibe-coding

💻 [System requirements](#-system-requirements) · 🧭 [Install](#-install) · 🎯 [Button map](#-button-map) · 🔧 [Common problems](#-common-problems)

An [AntiMicroX](https://github.com/AntiMicroX/antimicrox) profile that lets you drive AI coding agents (Claude Code, Codex) inside [herdr](https://herdr.dev) with an Xbox-layout gamepad: talk instead of type with Windows voice typing, approve prompts, move between panes and workspaces, and use the mouse, without going back to keyboard and mouse.

It uses only herdr's default shortcuts, so it also works when you attach to another computer with `herdr --remote`.

## 💻 System requirements

| Item | Needed |
| :--- | :--- |
| Computer | Windows 11 (the computer the gamepad is plugged into) |
| Gamepad | Xbox layout (XInput); optional back paddles and extra shoulder buttons |
| Mapper | AntiMicroX 3.6 or newer |
| Terminal | **WezTerm or the classic console (`conhost.exe`), not Windows Terminal**: see [Common problems](#-common-problems) |
| Voice | Windows voice typing (`Win+H`), built in |
| Input method | Microsoft Pinyin, if you switch Chinese / English with `Shift` |

## 🧭 Install

1. Download [`profiles/vibe-coding.gamecontroller.amgp`](profiles/vibe-coding.gamecontroller.amgp).
2. Open AntiMicroX, plug in the gamepad, click **Load** and pick the file.
3. In your gamepad vendor's software, set each extra button to copy a standard button (they cannot send keys of their own):

   | Extra button | Copies | Result |
   | :--- | :--- | :--- |
   | Back paddle (right) | Left stick click | Voice typing |
   | Back paddle (left) | View | Jump to the pane asking for approval |
   | Small shoulder (left) | Right stick click | `Alt+Tab` |
   | Small shoulder (right) | Menu | Hold for layer 2 |

   Any order works; the profile does not change.
4. Check: in WezTerm, press the left stick: the voice typing bar appears.

## 🎯 Button map

### Normal layer

| Button | Does | Sends |
| :--- | :--- | :--- |
| Left stick | Move the mouse (speed 100; change it in AntiMicroX → left stick → Mouse Settings) | |
| Right stick up / down | Scroll | mouse wheel |
| LT | herdr navigate mode: D-pad ↑↓ workspace, ←→ pane | `ctrl+b`, then `w` |
| RT | Switch Chinese / English | `Shift` |
| A | Confirm, send | `Enter` |
| B | Cancel | `Esc` |
| X | Delete a character | `Backspace` |
| Y | Complete | `Tab` |
| D-pad | Arrow keys | `↑ ↓ ← →` |
| Left stick click | Voice typing on / off | `Win+H` |
| Right stick click | Switch Windows window | `Alt+Tab` |
| View | Jump to the pane asking for approval | `ctrl+b`, then `o` |
| Menu (hold) | Layer 2 | |
| LB | Left click | |
| RB | Right click | |

### Layer 2 (hold Menu)

Mouse, scroll, LB and RB work as in the normal layer. LT and RT do nothing here.

| Button | Does | Sends |
| :--- | :--- | :--- |
| A | Zoom the pane | `ctrl+b`, then `z` |
| B | herdr session navigator | `ctrl+b`, then `g` |
| X | Claude Code permission mode | `Shift+Tab` |
| D-pad ↑ / ↓ | Page up / down | `PageUp` / `PageDown` |

To approve a prompt: View to jump to it, read it, D-pad to pick an option, A.

No button sends `ctrl+c`, so a stray press never interrupts an agent.

## 🔧 Common problems

| Problem | Cause and fix |
| :--- | :--- |
| D-pad ↑ moves focus to the tab bar; RT does not switch Chinese / English | • Windows Terminal reads the gamepad itself (Windows 11 controller navigation) on top of the keys AntiMicroX sends<br>• Use WezTerm or `conhost.exe` instead; both work |
| View does nothing | • herdr's `ctrl+b o` only jumps while a herdr pop-up notification is showing, and pop-ups are off by default<br>• Turn them on in herdr settings (`ctrl+b`, then `s`), notifications → `herdr`; the tab you are looking at never pops up |
| A `ctrl+b` button does nothing | • The profile releases `ctrl+b`, waits 60 ms, then sends the next key<br>• If your setup needs longer, raise the pause on that button in AntiMicroX |
