# Sine Stack

[한국어](README.md) · **English**

**One wave. Build your chain.**

Sine Stack is a macOS synthesizer from **WhiteSnake Studios**. Start with a single oscillator, then drag sound sources and effects into a chain. Put a sub oscillator after a drive block to keep the low end clean, or move it before the drive to hear both oscillators distort together. Independent LFOs let you animate the sound as you play.

**1.0.6** · macOS 11 or later · Universal (Apple Silicon and Intel) · AU, VST3 and Standalone

[Download the latest release](https://github.com/choi00608/Sine-Stack/releases/latest) · [Install](#installation) · [Play your first patch](#play-your-first-patch) · [Listen to the factory presets](#factory-presets)

![Sine Stack in the Synthwave theme with the envelope, EQ, audio chain and modulation controls visible](docs/images/sine-stack-overview.png)

## Factory presets

Choose **Factory** and select a sound by name. All ten presets come with the instrument. These eight-second WAV previews were recorded at 120 BPM.

| Preset | What to listen for |
|---|---|
| [Neon Sub](Factory%20Presets/Audio%20Previews/01%20Neon%20Sub.wav) | A rounded sine bass with light saturation and legato phrasing |
| [Glass Pluck](Factory%20Presets/Audio%20Previews/04%20Glass%20Pluck.wav) | A short attack followed by dotted-eighth ping-pong echoes |
| [Airlock Pad](Factory%20Presets/Audio%20Previews/07%20Airlock%20Pad.wav) | Noise and sine waves moving through a slow filter sweep and phaser |
| [Circuit Pulse](Factory%20Presets/Audio%20Previews/08%20Circuit%20Pulse.wav) | A held chord pulsing in eighth notes with the host tempo |

[Browse all ten audio previews](Factory%20Presets/Audio%20Previews/)

## Installation

Save your work and quit Sine Stack and your DAW. Use the same installation method for future updates to avoid duplicate plug-ins.

### Install for your account

The [Terminal installer](packaging/install.sh) installs or updates the AU, VST3 and standalone app together. It uses the tools included with macOS and runs without administrator privileges.

```sh
curl -fL --proto '=https' --proto-redir '=https' \
  https://github.com/choi00608/Sine-Stack/releases/latest/download/install.sh -o install.sh && bash install.sh
```

For subsequent updates, run the installed script.

```sh
bash "$HOME/Library/Application Support/SineStack/Installer/install.sh"
```

For an offline installation of 1.0.6, download `install.sh`, `SineStack-1.0.6-macOS-Universal.tar.gz` and `SHA256SUMS.txt` from the [same release](https://github.com/choi00608/Sine-Stack/releases/tag/v1.0.6). Open Terminal in the folder containing all three files and run the following command.

```sh
bash install.sh --archive "SineStack-1.0.6-macOS-Universal.tar.gz"
```

### Install for all users

Open the `.pkg` from [GitHub Releases](https://github.com/choi00608/Sine-Stack/releases). All three formats are selected by default. The installer requires administrator approval. GitHub's **Source code** archives contain the project files for developers.

| Format | Terminal | Package |
|---|---|---|
| AU | `~/Library/Audio/Plug-Ins/Components/` | `/Library/Audio/Plug-Ins/Components/` |
| VST3 | `~/Library/Audio/Plug-Ins/VST3/` | `/Library/Audio/Plug-Ins/VST3/` |
| Standalone | `~/Applications/Sine Stack.app` | `/Applications/Sine Stack.app` |

The app and plug-ins have ad hoc signatures. The package is unsigned. These releases lack Developer ID signing and Apple notarization, so macOS may block them. See the [installation guide in Korean](docs/installation.md) for help with installation, rescanning and switching methods.

Reopen your DAW or the standalone app after installation. Updates preserve your presets and settings. Current builds cover macOS only. Windows, Linux and AAX builds are unavailable.

## Play your first patch

1. In Logic Pro, create a software instrument track and choose **WhiteSnake Studios → Sine Stack** from the AU instruments menu. You can also launch **Sine Stack.app** on its own.
2. Choose **Factory → Neon Sub** and play a few notes on a MIDI controller or the on-screen keyboard. Use **All categories** to narrow the list to basses, leads or pads.
3. Drag the points on the **ADSR** graph or turn the matching knobs. Raise **Attack** for a softer onset and **Release** for a longer tail.
4. Use **AUDIO CHAIN → + Add** to add a source or effect. Click a block to edit it on the right. Drag it to change the order, toggle **ON / BYPASSED** to compare, or choose **Duplicate** to copy its settings. Click **x** to remove it.
5. Choose **MODULATION → + LFO** and assign a target. Try a filter cutoff first. Use **+ Target** to add another destination and adjust each **Depth** independently.
6. Choose **Save Preset**, pick a **Category**, then click **Continue**. Your patch appears in the **User** bank and the factory original stays intact.

For a simple starting chain, try **Oscillator → Drive → Filter → Delay → Reverb**. Audio flows from left to right. Each effect processes the sources to its left. An LFO starts affecting the sound once you assign a target.

## Instrument and effects

| Section | Controls and behavior |
|---|---|
| Sources | Sine, square and saw oscillators, sub oscillator, noise, tuning, pan and level |
| Playing modes | Eight-voice polyphony, Mono Retrigger, Mono Legato, MIDI velocity, pitch bend and an on-screen keyboard |
| Envelope | Global ADSR with linked knobs and draggable breakpoints |
| Pitch | Unison / Detune, Harmonizer, Glide and Live / Detail latency modes |
| Effects | Drive, Chorus, Delay, Reverb, Filter, Tremolo, Phaser and three-band EQ |
| EQ | Drag points on the response graph or adjust frequency, gain and Q for each band |
| Modulation | Up to eight targets per LFO, with independent depth for each target. Connections follow blocks when you reorder them. |
| Tempo | Host sync for LFOs and Delay, from whole notes to 64th notes, including dotted and triplet divisions |
| Output Scope | A separate waveform window with a stabilized single-cycle view, overlaid left and right channels, a live view and Freeze |
| Browser | Factory and User banks, category filters and previous/next navigation |
| Appearance | Seven [themes](docs/images/themes/), including Synthwave and Classic Green. Changing the theme leaves the patch untouched. |

**AUDIO CHAIN** and **MODULATION** share a limit of **32 blocks**. Presets and DAW sessions retain the block layout, settings and modulation assignments. User presets are readable JSON files with the `.sinestack` extension.

## Version and development

The version and build timestamp appear below the keyboard on the right. All three formats share the values in [version.json](version.json). The plug-in identifiers remain compatible with projects saved before the manufacturer name changed to WhiteSnake Studios.

The build system increments the patch version when source files, build definitions or release tools change. Rebuilding unchanged sources, retrying a failed build or reinstalling preserves the version. Keep shared changes in sync across the [AU](sine%20stack%20au/) and [VST3](sine%20stack%20vst3/) source trees.

Further documentation is available in Korean.

[Documentation index](docs/README.md) · [User guide](docs/user-guide.md) · [Factory presets](Factory%20Presets/README.md) · [Building from source](docs/development.md) · [Releases](docs/releases.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

## License

Sine Stack's original code and documentation are available under the [MIT License](LICENSE). Copyright (c) 2026 choi00608. Retain the copyright and permission notices when copying or distributing the software.

JUCE 8.0.12 is available under AGPLv3 or the JUCE commercial license. Signalsmith Stretch 1.3.2 and Linear 0.6.6 use the MIT License. See the [third-party notices](THIRD_PARTY_NOTICES.md) and [dependency notes in Korean](docs/reference/dependencies.md).

Starting with 1.0.6, each bundle includes the [third-party licence texts](packaging/licenses/THIRD-PARTY-LICENSES.txt) and [AGPLv3](packaging/licenses/AGPL-3.0.txt) in `Contents/Resources/`.
