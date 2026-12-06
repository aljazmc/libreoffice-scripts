"""FluidSynth without a sound card: offline rendering on the command line,
what to watch out for, the libfluidsynth API from Python and the
fluidsynth-scripts repository, from the FluidSynth 2.5.4 documentation in
~/Projects/zzz/docs/fluidsynth and the README of
github.com/aljazmc/fluidsynth-scripts. The typesetting keeps what fits into
one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "FluidSynth",
    "version": "2.5.4",
    "author": "Aljaž Mlinarič",
    "repository": "https://github.com/aljazmc/fluidsynth-scripts",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}

RUNNING = {"title": "Running FluidSynth headless", "chapters": [
    {"title": "Render a MIDI file", "weight": 0, "blocks": [
        ("text", "FluidSynth plays MIDI through a SoundFont. `-F` renders "
                 "to a file as fast as the CPU allows, about 60× real "
                 "time, with no sound card and no audio driver."),
        ("code", "fluidsynth -niq -g 0.6 -r 48000 \\\n"
                 "  -F out.wav song.sf2 song.mid\n"
                 "fluidsynth -niq -T flac -O s24 \\\n"
                 "  -F out.flac song.sf2 song.mid\n"
                 "fluidsynth -niq -T raw -O float \\\n"
                 "  -F out.raw song.sf2 song.mid"),
        ("text", "Several MIDI files render one after another into the "
                 "same file. The render runs until every voice is silent, "
                 "so the reverb tail is kept."),
    ]},
    {"title": "Options", "weight": 0.1, "blocks": [
        ("terms", [
            ("-n", "no MIDI input driver"),
            ("-i", "no interactive shell"),
            ("-q", "no welcome message"),
            ("-F FILE", "render the MIDI files into FILE"),
            ("-T TYPE", "file type: `wav`, `flac`, `oga`, `raw` …; "
                        "`-T help` lists them"),
            ("-O FMT", "sample format: `s16`, `s24`, `s32`, `float`"),
            ("-r RATE", "sample rate, default 44100"),
            ("-g GAIN", "master gain, default 0.2; 0.5–0.8 for a song"),
            ("-R 0 -C 0", "no reverb, no chorus"),
            ("-o NAME=V", "any setting, e.g. `synth.polyphony=1024`"),
            ("-a DRIVER", "live: `pulseaudio`, `pipewire`, `alsa`, "
                          "`jack`"),
        ]),
    ]},
    {"title": "Options first", "weight": 0.15, "blocks": [
        ("text", "On Alpine (musl) the options must come before the "
                 "SoundFont and the MIDI files: later ones are ignored, "
                 "and FluidSynth tries an audio driver and gives up."),
    ]},
    {"title": "Then encode with FFmpeg", "weight": 0.2, "blocks": [
        ("text", "`-F` guesses only WAV, FLAC and the like from the name: "
                 "an `.mp3` comes out a WAV. Render WAV or FLAC, then "
                 "encode:"),
        ("code", "ffmpeg -loglevel error -y \\\n"
                 "  -i out.wav -af \\\n"
                 "  loudnorm=I=-14:TP=-1 \\\n"
                 "  -ar 48000 -c:a libmp3lame \\\n"
                 "  -q:a 2 song.mp3"),
    ]},
    {"title": "Quiet logs", "weight": 0.4, "blocks": [
        ("text", "Every start probes all drivers; without a sound card "
                 "ALSA and JACK print about 60 harmless lines. Filter them "
                 "rather than hide stderr, which also hides a missing "
                 "file:"),
        ("code", "fluidsynth … 2>&1 | grep -vE \\\n"
                 "  \"^(ALSA lib|Cannot connect|\\\n"
                 "jack server|JackShm)\""),
    ]},
    {"title": "The shell", "weight": 0.5, "blocks": [
        ("text", "Without `-i` FluidSynth reads commands: `prog 0 40`, "
                 "`noteon 0 69 100`, `cc 0 64 127`, `select 1 1 128 25`, "
                 "`gain 0.8`, `quit`. List the presets of a font:"),
        ("code", "printf 'inst 1\\nquit\\n' | \\\n"
                 "  fluidsynth -n -q -a file \\\n"
                 "  -o audio.file.name=/dev/null \\\n"
                 "  font.sf2"),
    ]},
    {"title": "Live playback", "weight": 0.7, "blocks": [
        ("text", "With a sound server, `-a` plays instead of `-F`; a "
                 "container needs the server's socket mounted."),
        ("code", "fluidsynth -a pulseaudio -g 0.6 \\\n"
                 "  font.sf2 song.mid"),
    ]},
    {"title": "In Docker", "weight": 0.6, "blocks": [
        ("code", "docker run --rm \\\n"
                 "  -v \"$PWD:/work\" -w /work \\\n"
                 "  -v ~/sf2:/sf2:ro \\\n"
                 "  aljazmc/fluidsynth-alpine \\\n"
                 "  fluidsynth -niq -F out.wav \\\n"
                 "  /sf2/font.sf2 song.mid"),
        ("text", "The image holds FluidSynth, Python with NumPy, FFmpeg "
                 "and a General MIDI font in `$SOUNDFONT`."),
    ]},
    {"title": "Every setting", "weight": 0.8, "blocks": [
        ("text", "`fluidsynth -o help` lists all 74 settings."),
    ]},
]}

PRACTICES = {"title": "Headless pitfalls and good practices", "chapters": [
    {"title": "Settings come first", "weight": 0, "blocks": [
        ("text", "Settings are read when the synth is created: set "
                 "`synth.sample-rate` and the rest before "
                 "`new_fluid_synth()`. Since 2.0 an unknown name fails "
                 "instead of being created: check what `setnum`, `setint` "
                 "and `setstr` return."),
    ]},
    {"title": "Polyphony counts voices", "weight": 0.1, "blocks": [
        ("text", "`synth.polyphony`, 256 by default, counts voices, and a "
                 "note can start several: dense passages lose notes "
                 "without a word. Raise it, e.g. to 1024."),
    ]},
    {"title": "Bank, then program", "weight": 0.2, "blocks": [
        ("text", "A bank select acts at the next program change: send "
                 "`bank_select`, then `program_change`. Channel 9 is the "
                 "drums; elsewhere bank 128 selects a kit."),
    ]},
    {"title": "Velocity 0 is a note-off", "weight": 0.3, "blocks": [
        ("text", "A note-on with velocity 0 ends a note: a quiet note "
                 "never sounds and cuts off another one. Use 1 to 127. "
                 "Every note needs a note-off, or it holds."),
    ]},
    {"title": "Hashes of renders", "weight": 0.5, "blocks": [
        ("text", "Rendering is bit-exact, but float WAVs carry a PEAK "
                 "chunk with a time stamp: two identical renders have "
                 "different sums. Hash the samples, or render `s16`."),
    ]},
    {"title": "Levels", "weight": 0.4, "blocks": [
        ("text", "The default gain 0.2 peaks around -20 dBFS for one "
                 "instrument. Many loud channels at a high gain clip, and "
                 "the WAV writer clips at 0 dBFS: render at a moderate "
                 "gain, normalise in float."),
    ]},
    {"title": "ctypes", "weight": 0.15, "blocks": [
        ("bullets", [
            "Set `.restype = c_void_p` on every function that returns "
            "a pointer: the default int cuts 64-bit pointers, and the "
            "program crashes at random.",
            "Set `.argtypes`; pass names as bytes.",
            "Keep callbacks referenced while C may call them.",
        ]),
    ]},
    {"title": "The player offline", "weight": 0.25, "blocks": [
        ("text", "Set `player.timing-source` to `sample`, or the player "
                 "follows the wall clock. Render blocks of 1024 frames or "
                 "less: 4096 shifts notes. `synth.lock-memory=0` offline."),
    ]},
    {"title": "MIDI details", "weight": 0.6, "blocks": [
        ("bullets", [
            "Programs are 0-based; printed GM lists start at 1.",
            "Pitch bend: 0–16383, centre 8192, ±2 semitones unless "
            "`pitch_wheel_sens` says more.",
            "CC7 volume and CC11 expression multiply: CC7 for the mix, "
            "CC11 for swells.",
            "CC64 at 64 or more holds released notes.",
        ]),
    ]},
    {"title": "Reproducible", "weight": 0.7, "blocks": [
        ("text", "Seed every random choice, with `random.Random(SEED)` "
                 "and NumPy's `default_rng(SEED)`."),
    ]},
    {"title": "Loudness targets", "weight": 0.45, "blocks": [
        ("text", "Streaming -14 LUFS with true peaks under -1 dB; "
                 "podcasts -14 to -16; ambient and classical -18 to -23, "
                 "with more dynamics. `loudnorm` works at 192 kHz inside: "
                 "add `-ar 48000`."),
    ]},
    {"title": "Measure", "weight": 0.55, "blocks": [
        ("text", "Loudness and true peaks: FFmpeg's `ebur128` filter "
                 "with `peak=true`. Length: `ffprobe` with `-show_entries "
                 "format=duration`. Peaks in NumPy: `np.abs(x).max()`."),
    ]},
    {"title": "FFmpeg and MIDI", "weight": 0.35, "blocks": [
        ("text", "FFmpeg cannot read `.mid`: FluidSynth renders, FFmpeg "
                 "encodes. Opus and video want 48 kHz, so render at "
                 "`-r 48000`."),
    ]},
    {"title": "From 1.x", "weight": 0.65, "blocks": [
        ("bullets", [
            "`…_settings_getstr()` is gone: use `…_copystr()`.",
            "Toggles are ints, not \"yes\".",
            "`fluid_synth_process()` adds into zeroed buffers.",
            "Reverb and chorus calls take an effect group, `-1` for all.",
        ]),
    ]},
    {"title": "Drum kits", "weight": 0.75, "blocks": [
        ("text", "On channel 9 a program change picks a kit, e.g. 25 for "
                 "the TR-808."),
    ]},
]}

API = {"title": "Headless API: libfluidsynth from Python", "chapters": [
    {"title": "The objects", "weight": 0, "blocks": [
        ("terms", [
            ("settings", "every option, before anything is created"),
            ("synth", "send it MIDI, pull audio out of it"),
            ("player", "plays Standard MIDI Files into a synth"),
            ("file renderer", "player and synth to a sound file, as "
                              "`-F` does"),
            ("sequencer", "timed events and callbacks"),
            ("audio driver", "real-time output; offline needs none"),
        ]),
        ("text", "No package is needed: ctypes and NumPy reach "
                 "`libfluidsynth.so.3`."),
    ]},
    {"title": "Load the library", "weight": 0.1, "blocks": [
        ("code", "import ctypes as C\n"
                 "import numpy as np\n"
                 "lib = C.CDLL('libfluidsynth.so.3')\n"
                 "V, P, I = (C.c_void_p, C.c_char_p,\n"
                 "           C.c_int)\n"
                 "for name, res, args in [\n"
                 "  ('new_fluid_settings', V, []),\n"
                 "  ('new_fluid_synth', V, [V]),\n"
                 "  ('fluid_synth_sfload', I,\n"
                 "   [V, P, I]), …]:\n"
                 "    f = getattr(lib, name)\n"
                 "    f.restype = res\n"
                 "    f.argtypes = args"),
    ]},
    {"title": "A synth", "weight": 0.2, "blocks": [
        ("code", "s = lib.new_fluid_settings()\n"
                 "lib.fluid_settings_setnum(s,\n"
                 "    b'synth.sample-rate', 48000.0)\n"
                 "lib.fluid_settings_setnum(s,\n"
                 "    b'synth.gain', 0.5)\n"
                 "syn = lib.new_fluid_synth(s)\n"
                 "sf = lib.fluid_synth_sfload(syn,\n"
                 "    b'font.sf2', 1)"),
    ]},
    {"title": "MIDI messages", "weight": 0.4, "blocks": [
        ("terms", [
            ("fluid_synth_cc", "`(syn, chan, ctrl, value)`"),
            ("fluid_synth_pitch_bend", "`(syn, chan, 0..16383)`"),
            ("fluid_synth_bank_select", "`(syn, chan, bank)`"),
            ("fluid_synth_all_notes_off", "`(syn, chan)`"),
        ]),
    ]},
    {"title": "Notes into NumPy", "weight": 0.2, "blocks": [
        ("code", "ch, key = 0, 69\n"
                 "lib.fluid_synth_program_change(\n"
                 "    syn, ch, 40)\n"
                 "lib.fluid_synth_noteon(\n"
                 "    syn, ch, key, 100)\n"
                 "n = 48000\n"
                 "out = np.zeros((n, 2), np.float32)\n"
                 "p = out.ctypes.data\n"
                 "lib.fluid_synth_write_float(\n"
                 "    syn, n, p, 0, 2, p, 1, 2)\n"
                 "lib.fluid_synth_noteoff(\n"
                 "    syn, ch, key)"),
        ("text", "Left and right in one buffer with a stride of 2 fill an "
                 "`(n, 2)` array. Events between two writes land exactly "
                 "on the sample where the next write starts."),
    ]},
    {"title": "A MIDI file", "weight": 0.3, "blocks": [
        ("code", "lib.fluid_settings_setstr(s,\n"
                 "    b'player.timing-source',\n"
                 "    b'sample')\n"
                 "pl = lib.new_fluid_player(syn)\n"
                 "lib.fluid_player_add(pl, b'a.mid')\n"
                 "lib.fluid_player_play(pl)\n"
                 "while lib.fluid_player_get_status(\n"
                 "        pl) == 1:  # playing\n"
                 "    blocks.append(render(1024))"),
        ("text", "`fluid_player_add_mem()` plays MIDI bytes from memory. "
                 "`new_fluid_file_renderer()` and "
                 "`fluid_file_renderer_process_block()` write a file "
                 "instead."),
    ]},
    {"title": "Clean up", "weight": 0.5, "blocks": [
        ("code", "lib.delete_fluid_player(pl)\n"
                 "lib.delete_fluid_synth(syn)\n"
                 "lib.delete_fluid_settings(s)"),
    ]},
    {"title": "Sequencer", "weight": 0.6, "blocks": [
        ("text", "`new_fluid_sequencer2(0)` follows the synth's sample "
                 "clock, so it works offline; "
                 "`fluid_sequencer_register_fluidsynth()` connects it."),
    ]},
]}

REPOSITORY = {"title": "The fluidsynth-scripts repository", "chapters": [
    {"title": "What it is", "weight": 0, "blocks": [
        ("text", "Music written as code: Für Elise and Holst's The "
                 "Planets in simplified arrangements, written bar by bar "
                 "in a text notation, played through FluidSynth, mastered "
                 "with NumPy to -16 LUFS and encoded by FFmpeg to 22 "
                 "formats. github.com/aljazmc/fluidsynth-scripts"),
    ]},
    {"title": "Quick start", "weight": 0.1, "blocks": [
        ("code", "git clone --depth 1 \\\n"
                 "  https://github.com/aljazmc/\\\n"
                 "fluidsynth-scripts.git\n"
                 "cd fluidsynth-scripts\n"
                 "./project.sh \\\n"
                 "  simplified/beethoven-fur-elise \\\n"
                 "  mp3"),
        ("text", "The audio is written to "
                 "`build/beethoven-fur-elise.mp3`."),
    ]},
    {"title": "Requirements", "weight": 0.3, "blocks": [
        ("bullets", [
            "Python 3 with NumPy, `fluidsynth` and `ffmpeg` on the "
            "`PATH`.",
            "A General MIDI SoundFont: by default "
            "`/usr/share/sounds/sf2/FluidR3_GM.sf2` "
            "(`fluid-soundfont-gm`), or another in `SOUNDFONT`.",
            "FFmpeg with the encoders of your formats.",
        ]),
    ]},
    {"title": "Usage", "weight": 0.2, "blocks": [
        ("terms", [
            ("new P", "make a project from the template"),
            ("P FMT", "build one format of a project"),
            ("P all", "build every format"),
            ("all FMT", "build every project"),
            ("G all FMT", "build every project of a group"),
            ("P FMT clean", "remove one output"),
            ("P clean", "remove all outputs of a project"),
            ("clean", "remove `build/` and `npy/`"),
        ]),
        ("text", "Each is an argument list of `./project.sh`. A project "
                 "is named with its group, e.g. "
                 "`simplified/beethoven-fur-elise`; outputs stay flat, in "
                 "`build/beethoven-fur-elise.mp3`. Existing outputs are "
                 "skipped: clean them to rebuild."),
    ]},
    {"title": "Formats", "weight": 0.4, "blocks": [
        ("terms", [
            ("PCM", "`wav` `au` `aiff` `caf` `w64`"),
            ("Lossless", "`flac` `mka` `alac` `tta` `wv`"),
            ("Lossy", "`aac` `m4a` `ac3` `dts` `eac3` `mp2` `mp3` `ogg` "
                      "`opus` `wma`"),
            ("Video", "`mp4`: spectrogram and waveform"),
            ("Raw", "`npy`: float32 `(frames, 2)` in `npy/`"),
        ]),
        ("text", "All are rendered as 48 kHz stereo floats."),
    ]},
    {"title": "How it works", "weight": 0.3, "blocks": [
        ("code", "project.sh\n"
                 " └ python3 scripts/exportFMT.py P\n"
                 "    └ common.py load_project()\n"
                 "       └ P/name.py: name()\n"
                 "         Score: MIDI -> fluidsynth\n"
                 "         -F raw -> NumPy\n"
                 "    └ master(): -16 LUFS, -1 dBTP\n"
                 "    └ ffmpeg -f f32le -i pipe:0"),
    ]},
    {"title": "A project", "weight": 0.5, "blocks": [
        ("text", "A folder with `<name>.py`, whose `<name>()` returns a "
                 "float array of shape `(frames, 2)` at 48 kHz. `Score` "
                 "in `common.py` collects notes and controller changes in "
                 "seconds and renders them. `./project.sh new "
                 "example-tune00` starts one that plays a few notes."),
    ]},
    {"title": "Troubleshooting", "weight": 0.7, "blocks": [
        ("terms", [
            ("soundfont not found", "install `fluid-soundfont-gm` or set "
                                    "`SOUNDFONT`"),
            ("silent output", "`SOUNDFONT` is not a SoundFont: fix, "
                              "clean, build"),
            ("Unknown encoder", "FFmpeg lacks it: `ffmpeg -encoders`"),
            ("Skipping …", "the output exists: clean it first"),
        ]),
    ]},
    {"title": "The notation", "weight": 0.8, "blocks": [
        ("text", "`piano.py` writes music as text, a bar at a time, e.g. "
                 "`!mf c4 eb4:1/2 f#3+a3+d4:1.5 |`. `orchestra.py` gives "
                 "every part an instrument, a channel and a pan; "
                 "sustained instruments follow the dynamics through CC11, "
                 "struck ones through velocity."),
    ]},
]}

DOCUMENT = {
    "title": "FluidSynth headless reference",
    "quarters": [RUNNING, PRACTICES, API, REPOSITORY],
}
