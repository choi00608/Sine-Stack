"""Check the audited third-party texts against the local SDK and upstream notices."""
from pathlib import Path
import hashlib
import sys

root = Path(__file__).resolve().parents[2]
resources = root / "packaging/licenses"
text = " ".join((resources / "THIRD-PARTY-LICENSES.txt").read_text().split())


def require(value):
    if not value.strip() or " ".join(value.split()) not in text:
        raise ValueError(f"Missing licence or acknowledgement: {value[:75]}")


def check_file(path):
    require(path.read_text())


if hashlib.sha256((resources / "AGPL-3.0.txt").read_bytes()).hexdigest() != (
        "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0"):
    raise ValueError("AGPL-3.0.txt differs from the GNU text")

sdk = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "sine stack au/build/_deps/juce-src"
modules = sdk / "modules"
for path in ("juce_audio_plugin_client/AU/AudioUnitSDK/LICENSE.txt",
             "juce_audio_processors_headless/format_types/VST3_SDK/LICENSE.txt",
             "juce_core/zip/zlib/LICENSE", "juce_graphics/fonts/harfbuzz/COPYING",
             "juce_graphics/unicode/sheenbidi/LICENSE", "juce_graphics/image_formats/pnglib/LICENSE",
             "juce_audio_formats/codecs/flac/Flac Licence.txt",
             "juce_audio_formats/codecs/oggvorbis/Ogg Vorbis Licence.txt",
             "juce_audio_formats/codecs/oggvorbis/libvorbis-1.3.7/COPYING"):
    check_file(modules / path)
for phrase in ("This software is based in part on the work of the Independent JPEG Group.",
               "UNICODE LICENSE V3", "Zilong Tan", "Grigori Goronzy", "PreSonus Software Ltd.",
               "sheredom/json.h", "Jutta Degener and Carsten Bormann", "Josh Coalson",
               "HarfBuzz 10.1.0", "VST3 SDK 3.8.0", "SheenBidi", "FLAC 1.4.3"):
    require(phrase)

for project in ("sine stack au", "sine stack vst3"):
    source = root / project / "Source"
    credits = " ".join((source / "ThirdPartyNotices.txt").read_text().split())
    for name in ("Signalsmith-Stretch-LICENSE.txt", "signalsmith-linear/LICENSE.txt"):
        licence = (source / "ThirdParty" / name).read_text()
        if not licence.strip() or " ".join(licence.split()) not in credits:
            raise ValueError(f"Missing {project} Signalsmith credit for {name}")
print("PASS: JUCE 8.0.12, embedded licences and both copies of Signalsmith notices")
