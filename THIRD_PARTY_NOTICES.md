# Third-party notices

## JUCE 8.0.12

Sine Stack uses JUCE by Raw Material Software Limited. JUCE modules are available under the [GNU AGPLv3](https://www.gnu.org/licenses/agpl-3.0.en.html) or the [JUCE 8 commercial licence](https://juce.com/legal/juce-8-licence/). Sine Stack’s [MIT License](LICENSE) covers its original code and documentation. JUCE and its bundled components retain their own licences.

- [Framework licence and dependency notices](https://github.com/juce-framework/JUCE/blob/8.0.12/LICENSE.md)
- [JUCE source at tag 8.0.12](https://github.com/juce-framework/JUCE/tree/8.0.12) (commit `29396c22c93392d6738e021b83196283d6e4d850`)

CMake fetches JUCE at the pinned tag. Each AU, VST3 and standalone bundle includes the framework notice at `Contents/Resources/JUCE-LICENSE.md`.

## Signalsmith

[Signalsmith Stretch 1.3.2](https://github.com/Signalsmith-Audio/signalsmith-stretch) and [Signalsmith Linear 0.6.6](https://github.com/Signalsmith-Audio/linear) are distributed under the MIT License. See the [source revisions and local changes](sine%20stack%20au/Source/ThirdParty/README.md). Each bundle includes both [copyright and permission notices](sine%20stack%20au/Source/ThirdPartyNotices.txt) at `Contents/Resources/ThirdPartyNotices.txt`.

## macOS distribution

Each AU, VST3 and standalone bundle carries six files in `Contents/Resources/`. In addition to this index, the project LICENSE, JUCE-LICENSE.md and the Signalsmith notices in ThirdPartyNotices.txt, the bundles contain the [GNU AGPLv3 text](packaging/licenses/AGPL-3.0.txt) and the [combined third-party licence texts](packaging/licenses/THIRD-PARTY-LICENSES.txt). The AGPL text is provided for reference. Distributors must meet the conditions of their applicable JUCE licensing option.

The following dependencies were identified in the JUCE 8.0.12 macOS compiler inputs, including code the linker may discard. The combined file includes the individual licence and copyright notices.

| Use | Component | Licence |
|---|---|---|
| VST3 | Steinberg VST3 SDK 3.8.0, PreSonus extensions | MIT, public domain |
| AU | Apple AudioUnitSDK | Apache-2.0 |
| Text | HarfBuzz 10.1.0, SheenBidi | Old MIT with individual file notices, Apache-2.0 |
| Images | libpng 1.6.37, IJG jpeglib 9f | libpng, IJG |
| Compression | zlib 1.3.1 | Zlib |
| Audio | FLAC 1.4.3, Ogg and Vorbis (libvorbis 1.3.7) | BSD |

This software is based in part on the work of the Independent JPEG Group.

The combined file also includes notices for sheredom/json.h, Unicode data, Grigori Goronzy, Zilong Tan, Jutta Degener and Carsten Bormann. AudioUnitSDK and SheenBidi share the Apache licence text. The accompanying notes describe changes in the JUCE source tree.
