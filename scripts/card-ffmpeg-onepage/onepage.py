"""Headless card of FFmpeg, one page."""
import datetime
import os
import re
import xml.etree.ElementTree as ET

# --- content ------------------------------------------------------------------

# FFmpeg in scripts: the command line without a terminal, what to watch
# out for, filter graphs and ffprobe, and tested recipes, from the FFmpeg
# 7.1.5 documentation in ~/Projects/zzz/docs/ffmpeg. The typesetting keeps
# what fits into one page, the most important first.

SOFTWARE = {
    "name": "FFmpeg",
    "version": "7.1.5",
    "author": "Aljaž Mlinarič",
    "github": "aljazmc",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running FFmpeg headless", "chapters": [
    {"title": "The shape of a command", "weight": 0, "blocks": [
        code("ffmpeg [global] \\",
             "  [input options] -i in \\",
             "  [output options] out"),
        ("text", "Options apply to the next file named after them: "
                 "`-ss` before `-i` seeks the input, after it the "
                 "output. Every input and output can have its own."),
    ]},
    {"title": "For scripts", "weight": 0.05, "blocks": [
        code("ffmpeg -nostdin -hide_banner \\",
             "  -loglevel error -y \\",
             "  -i in.mov -c:v libx264 \\",
             "  -crf 23 out.mp4"),
        ("terms", [
            ("-nostdin", "do not read keys from stdin"),
            ("-y, -n", "overwrite, or never overwrite"),
            ("-loglevel error", "only errors; `-v warning` more"),
            ("-progress pipe:1", "`out_time=…`, `progress=end`"),
            ("-stats", "the progress line, also with `-v error`"),
            ("-threads N", "limit the threads"),
        ]),
    ]},
    {"title": "Exit status", "weight": 0.1, "blocks": [
        ("text", "0 on success, non-zero on any error: a missing input "
                 "gave 254. Errors go to stderr; the output file may "
                 "still exist, half written: write to a temporary name "
                 "and rename."),
    ]},
    {"title": "What is in a file", "weight": 0.1, "blocks": [
        code("ffprobe -v error -show_entries \\",
             "  format=duration:\\",
             "stream=codec_name,width,height \\",
             "  -of json in.mp4",
             "ffprobe -v error \\",
             "  -select_streams v:0 \\",
             "  -show_entries \\",
             "  stream=width,height \\",
             "  -of csv=p=0 in.mp4   # 1280,720"),
    ]},
    {"title": "What this build has", "weight": 0.15, "blocks": [
        ("text", "`ffmpeg -encoders`, `-decoders`, `-filters`, "
                 "`-formats`; `ffmpeg -h encoder=libx264` lists an "
                 "encoder's options. Here: libx264, libx265, libsvtav1, "
                 "libaom-av1, libvpx-vp9, libopus, libmp3lame, and "
                 "VAAPI for H.264, HEVC and AV1."),
    ]},
    {"title": "Hardware encoding", "weight": 0.2, "blocks": [
        code("ffmpeg -vaapi_device \\",
             "  /dev/dri/renderD128 -i in.mp4 \\",
             "  -vf 'format=nv12,hwupload' \\",
             "  -c:v h264_vaapi -qp 24 out.mp4"),
        ("text", "Fast, with larger files at the same quality. In "
                 "Docker pass `--device /dev/dri`."),
    ]},
    {"title": "Choosing codecs", "weight": 0.25, "blocks": [
        ("terms", [
            ("H.264", "`libx264 -crf 23`: plays everywhere"),
            ("H.265", "`libx265 -crf 28`: half the size, less support"),
            ("AV1", "`libsvtav1 -crf 35`: smallest, slow to encode"),
            ("VP9", "`libvpx-vp9 -crf 33 -b:v 0` for WebM"),
            ("audio", "`aac -b:a 128k`; `libopus -b:a 96k` in WebM"),
        ]),
        ("text", "Lower CRF is better and bigger; `-preset slow` is "
                 "smaller at the same CRF."),
    ]},
    {"title": "Pipes", "weight": 0.15, "blocks": [
        code("cat in.mp4 | ffmpeg -i pipe:0 \\",
             "  -c copy -f mp4 -movflags \\",
             "  frag_keyframe+empty_moov \\",
             "  pipe:1 | upload"),
        ("text", "Plain MP4 cannot go to a pipe: \"muxer does not "
                 "support non seekable output\". Fragmented MP4, MKV "
                 "or MPEG-TS can. `-f` names the format, since there is "
                 "no file name."),
    ]},
    {"title": "Times and logs", "weight": 0.25, "blocks": [
        ("bullets", [
            "Times: `90`, `1:30`, `00:01:30.500`; `-t` is a "
            "duration, `-to` an end time.",
            "`FFREPORT=file=job.log:level=32` writes a full log, "
            "whatever `-loglevel` says.",
        ]),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Cuts snap to keyframes", "weight": 0, "blocks": [
        code("ffmpeg -ss 3 -i in.mp4 -t 2 \\",
             "  -c copy cut.mp4    # 2.1 s",
             "ffmpeg -ss 3 -i in.mp4 -t 2 \\",
             "  -c:v libx264 -c:a aac x.mp4",
             "# 2.0 s"),
        ("text", "`-ss` before `-i` is fast; with `-c copy` the cut "
                 "starts at a keyframe. Re-encode for exact cuts."),
    ]},
    {"title": "Even sizes", "weight": 0.05, "blocks": [
        ("text", "yuv420p needs even width and height: `scale=641:-2` "
                 "still fails, \"width not divisible by 2\". `-2` "
                 "makes the computed side even; give the other one "
                 "even: `scale=640:-2`, `scale=-2:720`."),
    ]},
    {"title": "Loops eat stdin", "weight": 0.05, "blocks": [
        ("text", "In `while read f; do ffmpeg …; done < list` ffmpeg "
                 "reads the list as key presses: add `-nostdin`."),
    ]},
    {"title": "Joining", "weight": 0.1, "blocks": [
        ("text", "The concat demuxer needs equal codecs and settings. "
                 "Two stream-copied 2.1 s cuts joined into 5.2 s; "
                 "re-encoded parts gave 4.0 s, and the concat filter "
                 "4.2 s:"),
        code("ffmpeg -i a.mp4 -i b.mp4 \\",
             "  -filter_complex \\",
             "  '[0:v][0:a][1:v][1:a]\\",
             "concat=n=2:v=1:a=1[v][a]' \\",
             "  -map '[v]' -map '[a]' ab.mp4"),
    ]},
    {"title": "Streams are chosen for you", "weight": 0.15, "blocks": [
        ("text", "Without `-map` ffmpeg takes one video and one audio "
                 "stream, the \"best\". `-map 0` keeps all of them; "
                 "`-map 0:a:1` the second audio track."),
    ]},
    {"title": "Quality options", "weight": 0.15, "blocks": [
        ("text", "x264 ignores `-qscale` and `-sameq`: use `-crf`. "
                 "`-pix_fmt yuv420p` keeps 4:4:4 sources playable in "
                 "browsers."),
    ]},
    {"title": "Containers", "weight": 0.2, "blocks": [
        ("text", "\"Could not find tag for codec\": the container does "
                 "not allow that codec. MKV takes almost anything; MP4 "
                 "for the web needs `-movflags +faststart`."),
    ]},
    {"title": "HLS segments", "weight": 0.25, "blocks": [
        ("text", "Segments split only at keyframes: with x264's "
                 "default gap a 6 s video became one segment. "
                 "`-g 60 -keyint_min 60 -sc_threshold 0` at 30 fps "
                 "gave three of 2 s."),
    ]},
    {"title": "Good habits", "weight": 0.3, "blocks": [
        ("bullets", [
            "`ffprobe` first: know what you are converting",
            "test on 10 s: `-t 10`",
            "`-c copy` when nothing needs to change",
            "palettes for GIFs; `faststart` for MP4",
        ]),
    ]},
    {"title": "Not the same file", "weight": 0.2, "blocks": [
        ("text", "ffmpeg cannot write the file it reads: \"Output "
                 "in.mp4 same as Input #0 - exiting\". Write a new "
                 "file, then `mv` it."),
    ]},
    {"title": "Phone videos", "weight": 0.25, "blocks": [
        ("text", "Phones record a variable frame rate, which editors "
                 "and some players mishandle: `-fps_mode cfr -r 30`. "
                 "Rotation is metadata that ffmpeg applies itself; "
                 "`-noautorotate` keeps the raw frames."),
    ]},
    {"title": "Subtitles in MP4", "weight": 0.3, "blocks": [
        ("text", "MP4 takes text subtitles only as `mov_text`: "
                 "`-c:s mov_text`. SRT and ASS stay as they are in "
                 "MKV."),
    ]},
    {"title": "Length mismatches", "weight": 0.3, "blocks": [
        ("text", "With a new soundtrack longer than the video the "
                 "output runs to the longer one: `-shortest` ends with "
                 "the video."),
    ]},
]}

API = {"title": "Filters and ffprobe", "chapters": [
    {"title": "Filter graph syntax", "weight": 0, "blocks": [
        ("terms", [
            ("-vf, -af", "a chain for one video or audio stream"),
            ("a,b", "filters in a chain, one after another"),
            ("a;b", "separate chains"),
            ("[0:v] [out]", "stream labels: inputs and outputs"),
            ("key=val:k2=v2", "filter options"),
            ("-filter_complex", "graphs with several inputs"),
        ]),
        code("-filter_complex \\",
             "  '[0:v]scale=1280:-2[bg];\\",
             "[bg][1:v]overlay=W-w-10:10'"),
    ]},
    {"title": "Video filters", "weight": 0.05, "blocks": [
        ("terms", [
            ("scale=1280:-2", "resize, keep the aspect ratio"),
            ("crop=w:h:x:y", "cut out a rectangle"),
            ("fps=10", "change the frame rate"),
            ("setpts=PTS/2", "twice as fast"),
            ("overlay=x:y", "one picture over another"),
            ("drawtext", "`text='…':fontsize=24:x=10:y=10`"),
            ("subtitles=f.srt", "burn subtitles in"),
            ("transpose=1", "rotate 90° clockwise"),
            ("format=yuv420p", "pixel format, for players"),
            ("palettegen", "and `paletteuse` for GIFs"),
        ]),
    ]},
    {"title": "Audio filters", "weight": 0.1, "blocks": [
        ("terms", [
            ("loudnorm", "`I=-16:TP=-1.5:LRA=11` EBU R128"),
            ("volume=0.5", "or `volume=-6dB`"),
            ("atempo=2", "speed without pitch; 0.5 to 100"),
            ("afade", "`t=in:d=2`, `t=out:st=58:d=2`"),
            ("aresample=48000", "change the sample rate"),
            ("amix=inputs=2", "mix tracks"),
        ]),
    ]},
    {"title": "ffprobe", "weight": 0.15, "blocks": [
        ("terms", [
            ("-show_entries", "`format=duration`, `stream=codec_name`"),
            ("-select_streams", "`v:0`, `a`, `s`"),
            ("-of json", "also `csv=p=0`, `flat`, `default=nw=1`"),
            ("-count_frames", "count them; then `nb_read_frames`"),
            ("-show_frames", "every frame: `pict_type`, `pts_time`"),
        ]),
        code("ffprobe -v error -show_entries \\",
             "  format=duration -of csv=p=0 f"),
    ]},
    {"title": "Test sources", "weight": 0.25, "blocks": [
        code("ffmpeg -f lavfi -i \\",
             "  testsrc2=size=1280x720:rate=30\\",
             ":duration=6 -f lavfi \\",
             "  -i sine=frequency=440:\\",
             "duration=6 \\",
             "  -pix_fmt yuv420p test.mp4"),
        ("text", "A video with sound for trying commands; "
                 "`color=red:size=100x50` for overlays."),
    ]},
    {"title": "Stream specifiers", "weight": 0.2, "blocks": [
        ("terms", [
            ("v, a, s", "every video, audio, subtitle stream"),
            ("a:1", "the second audio stream"),
            ("1:v:0", "input 1, its first video stream"),
            ("m:language:slv", "streams tagged Slovenian"),
            ("-c:v, -b:a, -map", "take specifiers after `:`"),
        ]),
    ]},
    {"title": "Metadata", "weight": 0.3, "blocks": [
        code("ffmpeg -i in.mp4 -c copy \\",
             "  -metadata title=\"Ptuj\" \\",
             "  -metadata:s:a:0 language=slv \\",
             "  out.mp4",
             "ffmpeg -i in.mp4 -c copy \\",
             "  -map_metadata -1 clean.mp4"),
        ("text", "`-map_metadata -1` drops it all, GPS tags "
                 "included."),
    ]},
    {"title": "Rate control", "weight": 0.35, "blocks": [
        ("terms", [
            ("-crf", "constant quality; the size varies"),
            ("-b:v 4M", "an average bitrate"),
            ("-maxrate, -bufsize", "a ceiling, for streaming"),
            ("-g 60", "a keyframe at least every 60 frames"),
            ("-tune film", "also `animation`, `grain`, `stillimage`"),
        ]),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "For the web", "weight": 0, "blocks": [
        code("ffmpeg -i in.mov -c:v libx264 \\",
             "  -crf 23 -preset slow \\",
             "  -pix_fmt yuv420p -c:a aac \\",
             "  -b:a 128k -movflags +faststart \\",
             "  out.mp4"),
    ]},
    {"title": "Audio", "weight": 0.05, "blocks": [
        code("ffmpeg -i v.mp4 -vn \\",
             "  -c:a copy a.m4a",
             "ffmpeg -i a.wav -c:a libmp3lame \\",
             "  -q:a 2 a.mp3",
             "ffmpeg -i v.mp4 -af \\",
             "  loudnorm=I=-16:TP=-1.5:LRA=11 \\",
             "  -c:v copy out.mp4"),
    ]},
    {"title": "Pictures", "weight": 0.1, "blocks": [
        code("ffmpeg -ss 2 -i in.mp4 \\",
             "  -frames:v 1 -q:v 2 thumb.jpg",
             "ffmpeg -i in.mp4 -vf fps=1 \\",
             "  frame_%03d.png",
             "ffmpeg -framerate 30 \\",
             "  -i img_%04d.png -c:v libx264 \\",
             "  -pix_fmt yuv420p out.mp4"),
        ("text", "one thumbnail; a frame a second; a video from "
                 "numbered images."),
    ]},
    {"title": "A good GIF", "weight": 0.15, "blocks": [
        code("ffmpeg -i in.mp4 -vf \\",
             "  \"fps=10,scale=320:-1:\\",
             "flags=lanczos,split[a][b];\\",
             "[a]palettegen[p];\\",
             "[b][p]paletteuse\" out.gif"),
    ]},
    {"title": "Watermark", "weight": 0.2, "blocks": [
        code("ffmpeg -i in.mp4 -i logo.png \\",
             "  -filter_complex \\",
             "  'overlay=W-w-10:10' \\",
             "  -c:a copy out.mp4"),
    ]},
    {"title": "Faster", "weight": 0.25, "blocks": [
        code("ffmpeg -i in.mp4 -filter_complex \\",
             "  '[0:v]setpts=PTS/2[v];\\",
             "[0:a]atempo=2[a]' \\",
             "  -map '[v]' -map '[a]' fast.mp4"),
    ]},
    {"title": "HLS for streaming", "weight": 0.3, "blocks": [
        code("ffmpeg -i in.mp4 -c:v libx264 \\",
             "  -g 60 -keyint_min 60 \\",
             "  -sc_threshold 0 -c:a aac \\",
             "  -f hls -hls_time 2 \\",
             "  -hls_playlist_type vod \\",
             "  -hls_segment_filename \\",
             "  'seg_%03d.ts' index.m3u8"),
    ]},
    {"title": "A whole folder", "weight": 0.35, "blocks": [
        code("for f in *.mov; do",
             "  ffmpeg -nostdin -n -i \"$f\" \\",
             "    -c:v libx264 -crf 23 \\",
             "    \"${f%.mov}.mp4\" || echo \\",
             "    \"failed: $f\" >&2",
             "done"),
    ]},
    {"title": "New soundtrack", "weight": 0.2, "blocks": [
        code("ffmpeg -i v.mp4 -i music.wav \\",
             "  -map 0:v -map 1:a -c:v copy \\",
             "  -shortest out.mp4"),
    ]},
    {"title": "Subtitles", "weight": 0.25, "blocks": [
        code("ffmpeg -i v.mp4 -i s.srt \\",
             "  -map 0 -map 1 -c copy \\",
             "  -c:s mov_text soft.mp4",
             "ffmpeg -i v.mp4 \\",
             "  -vf subtitles=s.srt hard.mp4"),
        ("text", "switchable; burnt into the picture."),
    ]},
    {"title": "Side by side, compare", "weight": 0.3, "blocks": [
        code("ffmpeg -i a.mp4 -i b.mp4 \\",
             "  -filter_complex hstack ab.mp4",
             "ffmpeg -i a.mp4 -i b.mp4 \\",
             "  -lavfi ssim -f null -"),
        ("text", "SSIM `All:1.0` means identical."),
    ]},
    {"title": "Black borders", "weight": 0.4, "blocks": [
        code("ffmpeg -i in.mp4 -t 10 \\",
             "  -vf cropdetect -f null - \\",
             "  2>&1 | grep -o 'crop=.*' |",
             "  tail -1"),
        ("text", "then `-vf crop=…` with what it found."),
    ]},
]}

DOCUMENT = {
    "title": "FFmpeg headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}


# --- typesetting --------------------------------------------------------------

# Typeset a one-page card of a program as a flat ODT document: the
# typesetter of the cards.
#
# A card is the SOFTWARE of the content above (its name, version, author, the
# author's GitHub username and, for some, the repository of its scripts) and
# the DOCUMENT: a title and four quarters. A header puts the program and its
# version on the line of the title, and under it the author's GitHub
# username, a link to their profile, and the day the card was made. Below it
# the page is cut in quarters, once across and once down, and every quarter is a
# reference of its own, in two or three columns, as the DESIGN says.
#
# The page is one table of twelve narrow columns, so the quarters can have
# different numbers of columns: a quarter is six of them, a column of a
# quarter three (two columns) or two (three columns). Writer never flows text
# from one cell into the next, so the typesetter puts every paragraph into its
# column itself. Body text is 6 pt and chapter titles 8 pt bold, at fixed line
# heights; line wrapping is estimated from the width of the characters (exact
# for the monospaced code), and every chapter, paragraph, code block and list
# item has a priority: when a quarter holds more than fits, the least
# important items are left out, never shrunk.

NAMESPACES = {
    "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0",
    "style": "urn:oasis:names:tc:opendocument:xmlns:style:1.0",
    "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
    "table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
    "fo": "urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0",
    "svg": "urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0",
    "dc": "http://purl.org/dc/elements/1.1/",
    "draw": "urn:oasis:names:tc:opendocument:xmlns:drawing:1.0",
}

# the average advance of a character of English prose, spaces included, in
# ems, of the regular and the bold face
FONTS = {
    "Lato": (0.438, 0.443),
    "Liberation Sans": (0.442, 0.478),
    "Liberation Serif": (0.406, 0.431),
    "TeX Gyre Pagella": (0.443, 0.459),
    "TeX Gyre Heros": (0.441, 0.477),
    "TeX Gyre Termes": (0.404, 0.429),
    "DejaVu Sans": (0.504, 0.571),
    "DejaVu Serif": (0.514, 0.568),
    "Quicksand": (0.457, 0.482),
    "TeX Gyre Adventor": (0.476, 0.477),
    "TeX Gyre Bonum": (0.493, 0.529),
    "TeX Gyre Schola": (0.465, 0.522),
    "TeX Gyre Heros Cn": (0.361, 0.391),
    "Liberation Sans Narrow": (0.362, 0.392),
    "DejaVu Sans Mono": (0.602, 0.602),
    "Liberation Mono": (0.600, 0.600),
    "Noto Sans Mono": (0.600, 0.600),
    "C059": (0.469, 0.526),
    "P052": (0.448, 0.461),
    "Tuffy": (0.426, 0.458),
    "Nimbus Sans": (0.447, 0.482),
    "URW Gothic": (0.490, 0.495),
    "URW Bookman": (0.498, 0.532),
}
MONOSPACED = {"DejaVu Sans Mono", "Liberation Mono", "Noto Sans Mono"}

for prefix, uri in NAMESPACES.items():
    ET.register_namespace(prefix, uri)


def qualified(name):
    prefix, local = name.split(":")
    return f"{{{NAMESPACES[prefix]}}}{local}"


def element(parent, tag, **attributes):
    """Attribute names use "__" for ":" and "_" for "-", e.g.
    fo__font_size="10pt" sets fo:font-size."""
    return ET.SubElement(parent, qualified(tag),
                         {qualified(key.replace("__", ":").replace("_", "-")):
                          str(value) for key, value in attributes.items()})


def pt(value):
    return f"{value:g}pt"


def mix(start, end, t):
    """The color t of the way from start to end."""
    channels = [round(a + (b - a) * t) for a, b in
                zip(bytes.fromhex(start[1:]), bytes.fromhex(end[1:]))]
    return "#" + bytes(channels).hex()


def document_root(title, creator):
    """The root of a flat ODT text document with its title and creator."""
    root = ET.Element(qualified("office:document"))
    root.set(qualified("office:version"), "1.3")
    root.set(qualified("office:mimetype"),
             "application/vnd.oasis.opendocument.text")
    meta = element(root, "office:meta")
    element(meta, "dc:title").text = title
    element(meta, "dc:creator").text = creator
    return root


XLINK = "http://www.w3.org/1999/xlink"
ET.register_namespace("xlink", XLINK)

# A4 in points
PAGE_WIDTH, PAGE_HEIGHT = 595.28, 841.89
MARGIN_X = 22
MARGIN_Y = 20
TEXT_WIDTH = PAGE_WIDTH - 2 * MARGIN_X
TEXT_HEIGHT = PAGE_HEIGHT - 2 * MARGIN_Y

# the grid: twelve columns, six to a quarter
UNITS = 12
UNIT = TEXT_WIDTH / UNITS
SPANS = {2: 3, 3: 2}  # columns of a quarter -> units of a column
PAD = 4  # left and right padding of every cell
RULE = 0.5  # the line between the left and the right quarters

# sizes and fixed line heights, in points
BODY_SIZE, BODY_LINE = 6, 7.2
CODE_LINE = 7
CHAPTER_SIZE, CHAPTER_LINE = 8, 9.6
QUARTER_SIZE, QUARTER_LINE = 9, 11
TITLE_SIZE, TITLE_LINE = 15, 18
SOFTWARE_SIZE = 11  # the program and its version, on the title's line
META_SIZE, META_LINE = 7, 9

# vertical spacing
TITLE_AFTER = 2
META_PAD, META_BORDER = 3, 1
QUARTER_GAP = 6  # above the title of each quarter
QUARTER_PAD = 2  # inside the band of the title
CONTENT_TOP = 3  # between the band and the first chapter
CHAPTER_BEFORE, CHAPTER_AFTER = 3, 1
TEXT_AFTER, ITEM_AFTER = 2, 1
CODE_PAD, CODE_AFTER = 1, 2.5
HANG = 6  # the indent of the lines after the first of an item
# the empty paragraph Writer keeps after the table, and what stays free on
# the page in case the estimate of a line break is wrong
END_LINE = 2
SAFETY = 4
# what stays free at the foot of every column, for the same reason
RESERVE = 3
# proportional text is estimated a little narrower than its cell
NARROW = 0.96

MARKUP = re.compile(r"(\*\*.+?\*\*|`.+?`)")


# text: runs of (text, style), where the style is None, "strong" or "code"

def runs(text):
    """**bold** becomes strong and `code` code."""
    content = []
    for part in MARKUP.split(text):
        if part.startswith("**") and part.endswith("**"):
            content.append((part[2:-2], "strong"))
        elif part.startswith("`") and part.endswith("`"):
            content.append((part[1:-1], "code"))
        elif part:
            content.append((part, None))
    return content


def em(design, style, bold=False, size=BODY_SIZE):
    """The width of a character of the style in points."""
    if style == "code":
        return FONTS[design["code_font"]][0] * size
    regular, heavy = FONTS[design["font"]]
    return (heavy if bold or style == "strong" else regular) * size


def count_lines(content, width, design, hang=0, bold=False, size=BODY_SIZE):
    """How many lines the runs take in the width, the lines after the first
    indented by hang. Words wrap at spaces; a word longer than a line
    breaks where the line ends, as Writer breaks it."""
    lines, x, room = 1, 0.0, width
    for text, style in content:
        char = em(design, style, bold, size)
        scale = 1 if style == "code" or design["font"] in MONOSPACED \
            else 1 / NARROW
        for index, word in enumerate(text.split(" ")):
            space = char * scale if index else 0
            wide = len(word) * char * scale
            if x and x + space + wide > room:
                lines, x, room = lines + 1, 0.0, width - hang
                space = 0
            while wide > room:
                # a word wider than the line breaks at its end
                wide -= room
                lines, room = lines + 1, width - hang
            x += space + wide
    return lines


def code_lines(text, width, design):
    """The lines of a code block: every line of the text, wrapped at its
    spaces where it is wider than the block."""
    chars = max(1, int(width / em(design, "code")))
    total = 0
    for line in text.split("\n"):
        count, used = 1, 0
        for index, word in enumerate(line.split(" ")):
            add = len(word) + (1 if index else 0)
            if used and used + add > chars:
                count, used = count + 1, len(word)
            else:
                used += add
            while used > chars:
                count, used = count + 1, used - chars
        total += count
    return total


# the items of a quarter

class Item:
    """A chapter title, a paragraph, a code block or one entry of a list,
    with its priority (lower is more important) and its height in the
    column."""

    def __init__(self, kind, content, weight, chapter):
        self.kind, self.content = kind, content
        self.weight, self.chapter = weight, chapter
        self.height = 0.0

    def measure(self, width, design):
        if self.kind == "chapter":
            lines = count_lines([(self.content, None)], width, design,
                                bold=True, size=CHAPTER_SIZE)
            self.height = CHAPTER_BEFORE + lines * CHAPTER_LINE \
                + CHAPTER_AFTER
        elif self.kind == "code":
            lines = code_lines(self.content, width - 2 * CODE_PAD - 2,
                               design)
            self.height = 2 * CODE_PAD + lines * CODE_LINE + CODE_AFTER
        elif self.kind == "text":
            lines = count_lines(runs(self.content), width, design)
            self.height = lines * BODY_LINE + TEXT_AFTER
        else:
            lines = count_lines(self.runs(), width, design, HANG)
            self.height = lines * BODY_LINE + ITEM_AFTER
        return self

    def runs(self):
        if self.kind == "term":
            term, text = self.content
            return [(term, "code"), (" ", None), *runs(text)]
        if self.kind == "bullet":
            return [("•", None), (" ", None), *runs(self.content)]
        return runs(self.content)


def quarter_items(quarter):
    """The items of a quarter in reading order. A chapter's items follow
    its title, each step less important than the one before."""
    items = []
    for number, chapter in enumerate(quarter["chapters"]):
        weight = chapter.get("weight", number)
        step = chapter.get("step", 0.1)
        items.append(Item("chapter", chapter["title"], weight, number))
        for index, block in enumerate(chapter["blocks"]):
            kind, value = block
            base = weight + step * (index + 1)
            if kind in ("terms", "bullets"):
                for inner, entry in enumerate(value):
                    items.append(Item(kind[:-1], entry,
                                      base + step / 10 * inner, number))
            else:
                items.append(Item(kind, value, base, number))
    return items


def flow(items, columns, room):
    """Put the items into the columns, top to bottom and left to right; a
    chapter title stays with the item after it. Returns the columns, or
    None when they do not fit."""
    placed = [[] for _ in range(columns)]
    used = [0.0] * columns
    column = 0
    index = 0
    while index < len(items):
        group = [items[index]]
        if items[index].kind == "chapter" and index + 1 < len(items) \
                and items[index + 1].chapter == items[index].chapter:
            group.append(items[index + 1])
        height = sum(item.height for item in group)
        while used[column] + height > room:
            column += 1
            if column == columns:
                return None
        placed[column].extend(group)
        used[column] += height
        index += len(group)
    return placed


def choose(items, columns, room):
    """The most important items that fit into the columns, in their order,
    and the items left out."""
    kept = list(items)
    left_out = []
    while True:
        # a chapter title without any of its items is left out too
        chapters = {item.chapter for item in kept if item.kind != "chapter"}
        orphans = [item for item in kept
                   if item.kind == "chapter" and item.chapter not in chapters]
        for item in orphans:
            kept.remove(item)
            left_out.append(item)
        placed = flow(kept, columns, room)
        if placed is not None:
            break
        drop = max((item for item in kept if item.kind != "chapter"),
                   key=lambda item: item.weight)
        kept.remove(drop)
        left_out.append(drop)
    # leaving out a big item can make room for a smaller one left out
    # before it: take back what fits, the most important first
    for item in sorted(left_out, key=lambda item: item.weight):
        if item.kind == "chapter" or item not in left_out:
            continue
        title = next(other for other in items if other.kind == "chapter"
                     and other.chapter == item.chapter)
        back = {item} | ({title} if title in left_out else set())
        trial = [other for other in items if other in kept or other in back]
        trial_placed = flow(trial, columns, room)
        if trial_placed is not None:
            kept, placed = trial, trial_placed
            left_out = [other for other in left_out if other not in back]
    return placed, left_out


# the page

def header_height(software, document, design):
    # the author and the date share one line, at its two ends
    return TITLE_LINE + TITLE_AFTER + META_LINE + META_PAD + META_BORDER


def created():
    """The day the card is made, e.g. 6 December 2026."""
    today = datetime.date.today()
    return f"{today.day} {today:%B %Y}"


def quarter_band():
    return QUARTER_GAP + 2 * QUARTER_PAD + QUARTER_LINE


def content_height(software, document, design):
    """The height of the content row of a quarter: half of what the header,
    the bands and the end of the page leave."""
    free = (TEXT_HEIGHT - header_height(software, document, design)
            - 2 * quarter_band() - END_LINE - SAFETY)
    return free / 2


def column_width(columns, last):
    """The width of the text of a column of a quarter of the columns; the
    last column of a left quarter has the rule on its right."""
    return SPANS[columns] * UNIT - 2 * PAD - (RULE if last else 0)


def compose(software, document, design):
    """The quarters as their columns of items, the items left out of each
    and the share of the room the items fill."""
    height = content_height(software, document, design)
    room = height - CONTENT_TOP - RESERVE
    layout, missing, used, total = [], [], 0.0, 0.0
    for position, quarter in enumerate(document["quarters"]):
        columns = design["columns"][position]
        left = position % 2 == 0
        items = quarter_items(quarter)
        widths = [column_width(columns, left and index == columns - 1)
                  for index in range(columns)]
        # the narrowest column decides where a paragraph wraps
        for item in items:
            item.measure(min(widths), design)
        placed, left_out = choose(items, columns, room)
        layout.append(placed)
        missing.append(left_out)
        used += sum(item.height for column in placed for item in column)
        total += room * columns
    return layout, missing, used / total, height


def stylesheet(styles, design):
    """The paragraph and text styles of the card."""
    accent = design["accent"]
    ink = design.get("ink", "#1f2328")
    muted = design.get("muted", "#5b6470")
    font, code = design["font"], design["code_font"]

    def paragraph(name, size, line, font_name=font, bold=False, color=ink,
                  **properties):
        style = element(styles, "style:style", style__name=name,
                        style__family="paragraph")
        element(style, "style:paragraph-properties",
                fo__line_height=pt(line), fo__orphans=1, fo__widows=1,
                **{"fo__margin_top": "0pt", "fo__margin_bottom": "0pt",
                   "fo__margin_left": "0pt", "fo__text_indent": "0pt",
                   **properties})
        element(style, "style:text-properties", style__font_name=font_name,
                fo__font_size=pt(size), fo__color=color,
                fo__font_weight="bold" if bold else "normal",
                style__font_weight_complex="bold" if bold else "normal")

    paragraph("title", TITLE_SIZE, TITLE_LINE, bold=True, color=accent,
              fo__margin_bottom=pt(TITLE_AFTER))
    # the program and its version, at the right end of the title's line
    title = styles[-1].find(qualified("style:paragraph-properties"))
    element(element(title, "style:tab-stops"), "style:tab-stop",
            style__type="right", style__position=pt(TEXT_WIDTH))
    paragraph("meta", META_SIZE, META_LINE, color=muted,
              fo__padding_bottom=pt(META_PAD),
              fo__border_bottom=f"{pt(META_BORDER)} solid {accent}")
    # the date at the end of the author's line
    meta = styles[-1].find(qualified("style:paragraph-properties"))
    element(element(meta, "style:tab-stops"), "style:tab-stop",
            style__type="right", style__position=pt(TEXT_WIDTH))

    paragraph("quarter", QUARTER_SIZE, QUARTER_LINE, bold=True,
              color="#ffffff", fo__background_color=accent,
              fo__padding_top=pt(QUARTER_PAD),
              fo__padding_bottom=pt(QUARTER_PAD), fo__padding_left="3pt")
    paragraph("chapter", CHAPTER_SIZE, CHAPTER_LINE, bold=True, color=accent,
              fo__margin_top=pt(CHAPTER_BEFORE),
              fo__margin_bottom=pt(CHAPTER_AFTER))
    paragraph("text", BODY_SIZE, BODY_LINE, fo__margin_bottom=pt(TEXT_AFTER))
    paragraph("item", BODY_SIZE, BODY_LINE, fo__margin_bottom=pt(ITEM_AFTER),
              fo__margin_left=pt(HANG), fo__text_indent=pt(-HANG))
    paragraph("code", BODY_SIZE, CODE_LINE, font_name=code,
              fo__margin_bottom=pt(CODE_AFTER),
              fo__background_color=mix(accent, "#ffffff", 0.92),
              fo__padding_top=pt(CODE_PAD), fo__padding_bottom=pt(CODE_PAD),
              fo__padding_left=pt(CODE_PAD + 1),
              fo__padding_right=pt(CODE_PAD + 1))
    paragraph("end", END_LINE, END_LINE)

    for name, properties in (
            ("strong", {"fo__font_weight": "bold", "fo__color": ink}),
            ("label", {"fo__font_weight": "bold", "fo__color": accent}),
            ("code", {"style__font_name": code,
                      "fo__color": mix(accent, ink, 0.5)}),
            ("link", {"fo__color": accent}),
            ("software", {"fo__font_size": pt(SOFTWARE_SIZE),
                          "fo__color": ink})):
        style = element(styles, "style:style", style__name=name,
                        style__family="text")
        element(style, "style:text-properties", **properties)


def write_runs(paragraph, content):
    last = None
    for text, style in content:
        if style:
            last = element(paragraph, "text:span", text__style_name=style)
            last.text = text
        elif last is None:
            paragraph.text = (paragraph.text or "") + text
        else:
            last.tail = (last.tail or "") + text
    return paragraph


def write_code(cell, text):
    """A code block: its lines, with their spaces kept, in one paragraph."""
    paragraph = element(cell, "text:p", text__style_name="code")
    last = None

    def add(part):
        nonlocal last
        if last is None:
            paragraph.text = (paragraph.text or "") + part
        else:
            last.tail = (last.tail or "") + part

    for number, line in enumerate(text.split("\n")):
        if number:
            last = element(paragraph, "text:line-break")
        for index, piece in enumerate(re.split(r"( {2,})", line)):
            if index % 2:
                # a run of spaces: one space and the rest as text:s
                add(" ")
                last = element(paragraph, "text:s", text__c=len(piece) - 1)
            elif piece:
                add(piece)


def write_item(cell, item):
    if item.kind == "chapter":
        element(cell, "text:p", text__style_name="chapter").text = \
            item.content
    elif item.kind == "code":
        write_code(cell, item.content)
    elif item.kind == "text":
        write_runs(element(cell, "text:p", text__style_name="text"),
                   runs(item.content))
    else:
        write_runs(element(cell, "text:p", text__style_name="item"),
                   item.runs())


def page_styles(root, automatic):
    layout = element(automatic, "style:page-layout", style__name="page")
    element(layout, "style:page-layout-properties",
            fo__page_width=pt(PAGE_WIDTH), fo__page_height=pt(PAGE_HEIGHT),
            fo__margin_top=pt(MARGIN_Y), fo__margin_bottom=pt(MARGIN_Y),
            fo__margin_left=pt(MARGIN_X), fo__margin_right=pt(MARGIN_X),
            style__print_orientation="portrait")
    return element(element(root, "office:master-styles"), "style:master-page",
                   style__name="Standard", style__page_layout_name="page")


def grid_styles(automatic, design, height):
    """The table of the quarters: its twelve columns, the rows of the
    bands and of the content, and the cells."""
    rule = f"{pt(RULE)} solid {mix(design.get('muted', '#5b6470'), '#ffffff', 0.5)}"
    table = element(automatic, "style:style", style__name="Grid",
                    style__family="table")
    element(table, "style:table-properties", style__width=pt(TEXT_WIDTH),
            table__align="margins", fo__margin_top="0pt",
            fo__margin_bottom="0pt", style__may_break_between_rows="false")
    column = element(automatic, "style:style", style__name="Grid.unit",
                     style__family="table-column")
    element(column, "style:table-column-properties",
            style__column_width=pt(UNIT))
    row = element(automatic, "style:style", style__name="Grid.content",
                  style__family="table-row")
    element(row, "style:table-row-properties",
            style__min_row_height=pt(height), fo__keep_together="always")

    def cell(name, top, border=None):
        style = element(automatic, "style:style", style__name=name,
                        style__family="table-cell")
        properties = {"fo__padding_top": pt(top), "fo__padding_bottom": "0pt",
                      "fo__padding_left": pt(PAD),
                      "fo__padding_right": pt(PAD), "fo__border": "none"}
        if border:
            properties["fo__border_right"] = border
        element(style, "style:table-cell-properties",
                style__vertical_align="top", **properties)

    cell("Grid.band", QUARTER_GAP)
    cell("Grid.text", CONTENT_TOP)
    cell("Grid.ruled", CONTENT_TOP, rule)


def write_grid(body, document, design, layout):
    table = element(body, "table:table", table__name="Quarters",
                    table__style_name="Grid")
    element(table, "table:table-column", table__style_name="Grid.unit",
            table__number_columns_repeated=UNITS)
    quarters = document["quarters"]
    for top in (0, 2):
        band = element(table, "table:table-row")
        for position in (top, top + 1):
            cell = element(band, "table:table-cell",
                           table__style_name="Grid.band",
                           table__number_columns_spanned=UNITS // 2,
                           office__value_type="string")
            number = position + 1
            element(cell, "text:p", text__style_name="quarter").text = \
                f"{number}  {quarters[position]['title']}"
            for _ in range(UNITS // 2 - 1):
                element(band, "table:covered-table-cell")
        content = element(table, "table:table-row",
                          table__style_name="Grid.content")
        for position in (top, top + 1):
            columns = layout[position]
            span = SPANS[len(columns)]
            for index, items in enumerate(columns):
                ruled = position % 2 == 0 and index == len(columns) - 1
                cell = element(content, "table:table-cell",
                               table__style_name="Grid.ruled" if ruled
                               else "Grid.text",
                               table__number_columns_spanned=span,
                               office__value_type="string")
                for item in items:
                    write_item(cell, item)
                if not items:
                    element(cell, "text:p", text__style_name="end")
                for _ in range(span - 1):
                    element(content, "table:covered-table-cell")


def typeset(software, document, design, pages=1):
    """The flat ODT document of the card. A card is one page."""
    if pages != 1:
        raise ValueError("a card is one page")
    layout, _, _, height = compose(software, document, design)
    name = f"{software['name']} {software['version']}"
    root = document_root(f"{name} – {document['title']}",
                         software["author"])
    faces = element(root, "office:font-face-decls")
    for font in sorted({design["font"], design["code_font"]}):
        element(faces, "style:font-face", style__name=font,
                svg__font_family=f"'{font}'")
    styles = element(root, "office:styles")
    default = element(styles, "style:default-style",
                      style__family="paragraph")
    element(default, "style:text-properties", style__font_name=design["font"],
            fo__language="en", fo__country="GB", fo__hyphenate="false")
    stylesheet(styles, design)
    automatic = element(root, "office:automatic-styles")
    grid_styles(automatic, design, height)
    page_styles(root, automatic)

    body = element(element(root, "office:body"), "office:text")
    title = element(body, "text:p", text__style_name="title")
    title.text = document["title"]
    element(title, "text:tab")
    element(title, "text:span", text__style_name="software").text = \
        f"{software['name']} {software['version']}"
    meta = element(body, "text:p", text__style_name="meta")
    write_runs(meta, [("Author: ", "label")])
    # the author's GitHub username, a link to their profile
    link = element(meta, "text:a")
    link.set(f"{{{XLINK}}}type", "simple")
    link.set(f"{{{XLINK}}}href", f"https://github.com/{software['github']}")
    element(link, "text:span", text__style_name="link").text = \
        software["github"]
    element(meta, "text:tab")
    write_runs(meta, [("Created: ", "label"), (created(), None)])
    write_grid(body, document, design, layout)
    element(body, "text:p", text__style_name="end")
    return ET.tostring(root, encoding="unicode", xml_declaration=True)


def left_out(software, document, design):
    """What each quarter leaves out, to see what does not fit."""
    _, missing, _, _ = compose(software, document, design)
    return [[(item.kind, item.content) for item in items]
            for items in missing]


# --- design -------------------------------------------------------------------

DESIGN = {"accent": "#2b6b1f",
          "font": "Lato",
          "code_font": "DejaVu Sans Mono",
          # the columns of the quarters: running, practices, API, recipes
          "columns": (2, 2, 2, 2)}


def onepage():
    return typeset(SOFTWARE, DOCUMENT, DESIGN, 1)


def load_project(target):
    """Typeset the document and return it with the output path (without
    extension) inside the root-level target directory, named after the
    project's folder; the exporters and saveodf.py call it."""
    project_dir = os.path.dirname(os.path.abspath(__file__))
    target_dir = os.path.join(os.path.dirname(os.path.dirname(project_dir)), target)
    os.makedirs(target_dir, exist_ok=True)
    return onepage(), os.path.join(target_dir, os.path.basename(project_dir))


if __name__ == "__main__":
    print(onepage())
