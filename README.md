# 🎮 gamepad-vibe-coding

> [!TIP]
> **[🎮 Open Pad Studio — Gamepad Profile Editor](https://musetee.github.io/gamepad-vibe-coding/)**
> Customize button mappings in your browser and import or export AntiMicroX profiles.

![A gamepad drives a terminal: left stick starts voice typing, A sends, A approves the edit](assets/demo.svg)

💻 [System requirements](#-system-requirements) · 🧭 [Install](#-install) · 🎯 [Button map](#-button-map) · 🔧 [Common problems](#-common-problems)

An [AntiMicroX](https://github.com/AntiMicroX/antimicrox) profile that lets you drive AI coding agents (Claude Code, Codex) in a terminal with an Xbox-layout gamepad: talk instead of type with Windows voice typing, approve prompts, copy, paste, take screenshots, open, refresh and close browser tabs, zoom web pages, and use the mouse, without going back to keyboard and mouse.

It sends only plain keys and mouse buttons, no terminal-multiplexer shortcuts, so it works in any terminal or app.

## 💻 System requirements

| Item | Needed |
| :--- | :--- |
| Computer | Windows 11 (the computer the gamepad is plugged into) |
| Gamepad | Xbox layout (XInput); optional back paddles and extra shoulder buttons |
| Mapper | AntiMicroX 3.6 or newer |
| Terminal | **WezTerm or the classic console (`conhost.exe`), not Windows Terminal**: see [Common problems](#-common-problems) |
| Voice | Windows voice typing (`Win+H`), built in |

## 🧭 Install

1. Download [`profiles/vibe-coding.gamecontroller.amgp`](profiles/vibe-coding.gamecontroller.amgp).
2. Open AntiMicroX, plug in the gamepad, click **Load** and pick the file.
3. In your gamepad vendor's software, set each extra button to copy a standard button (they cannot send keys of their own):

   | Extra button | Copies | Result |
   | :--- | :--- | :--- |
   | Back paddle (right) | Left stick click | Voice typing |
   | Back paddle (left) | View | Refresh (`F5`) |
   | Small shoulder (left) | Right stick click | `Alt+Tab` |
   | Small shoulder (right) | Menu | Nothing yet |

   Any order works; the profile does not change.
4. Check: in WezTerm, press the left stick: the voice typing bar appears.

## 🎯 Button map

### Normal layer

| Button | Does | Sends |
| :--- | :--- | :--- |
| Left stick | Move the mouse (speed 125; change it in AntiMicroX → left stick → Mouse Settings) | |
| Right stick up / down | Scroll | mouse wheel |
| Right stick ← / → | Scroll sideways | horizontal mouse wheel |
| Right stick click | Switch Windows window | `Alt+Tab` |
| View | Refresh (browser page) | `F5` |
| LB | Left click | |
| RB | Right click | |
| LT (hold) | Layer 2 | |
| RT | Paste | `Ctrl+V` |
| A | Confirm, send | `Enter` |
| B | Cancel | `Esc` |
| X | Delete a character; hold to keep deleting (turbo, 10 per second) | `Backspace` |
| Y | Screenshot | `Win+Shift+S` |
| D-pad | Arrow keys; hold to repeat (turbo, 10 per second) | `↑ ↓ ← →` |
| Left stick click | Voice typing on / off | `Win+H` |

Menu does nothing yet.

The right stick is four-way on both layers (AntiMicroX → right stick → Stick Mode), so a diagonal push does only one thing.

### Layer 2 (hold LT)

Mouse and RB work as in the normal layer.

| Button | Does | Sends |
| :--- | :--- | :--- |
| RT | Copy (so LT + RT = `Ctrl+C`) | `Ctrl+C` |
| LB | Open the link under the mouse (terminal: in the browser; browser: in a new tab) | `Ctrl` + left click |
| Right stick up / down | Zoom the web page in / out | `Ctrl` + mouse wheel |
| Right stick ← / → | Previous / next browser tab | `Ctrl+Shift+Tab` / `Ctrl+Tab` |
| Right stick click | Reset zoom to 100% | `Ctrl+0` |
| B | Close the browser tab | `Ctrl+W` |
| X | Claude Code permission mode | `Shift+Tab` |
| D-pad ↑ / ↓ | Page up / down | `PageUp` / `PageDown` |
| D-pad ← / → | Browser back / forward | `Alt+←` / `Alt+→` |

To approve a prompt: D-pad to pick an option, A.

Press LT first, then RT: pressing RT first pastes before the layer switches.

`Ctrl+C` is only on layer 2 because in a terminal it interrupts the running program, and pressed twice it quits Claude Code.

In a terminal, `Ctrl+W` (LT + B) does not close anything: it deletes the word before the cursor.

## 🔧 Common problems

| Problem | Cause and fix |
| :--- | :--- |
| D-pad ↑ moves focus to the tab bar | • Windows Terminal reads the gamepad itself (Windows 11 controller navigation) on top of the keys AntiMicroX sends<br>• Use WezTerm or `conhost.exe` instead; both work |
| Holding X or the D-pad acts only once | • Windows repeats a held key only for a real keyboard; keys AntiMicroX sends are pressed once<br>• So X and the D-pad use AntiMicroX turbo: they press again every 100 ms while held<br>• To change the speed: AntiMicroX → that button → Turbo interval. Below about 70 ms a short tap can act twice |
| RT or layer-2 RT works in the browser but not in the terminal | • Some terminals copy and paste text only with `Ctrl+Shift+C` / `Ctrl+Shift+V`<br>• Change that button's keys in AntiMicroX, or turn on `Ctrl+C` / `Ctrl+V` in the terminal's settings |
