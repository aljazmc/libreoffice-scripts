"""FFmpeg in scripts: the command line without a terminal, what to watch
out for, filter graphs and ffprobe, and tested recipes, from the FFmpeg
7.1.5 documentation in ~/Projects/zzz/docs/ffmpeg. The typesetting keeps
what fits into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "FFmpeg",
    "version": "7.1.5",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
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
