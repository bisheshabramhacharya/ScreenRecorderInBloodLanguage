# Screen Recorder in Blood Language

Records the main monitor (1080p, 60 fps), game sound and microphone. All app code is Blood.

- **Ctrl+Alt+R**: start or stop
- **Ctrl+Alt+F**: mark a "look at this" moment
- Timer: bottom right of the second monitor. Click it to start or stop, click x to quit.

Recordings: `Videos\Recordings\2027-01 January\01 Friday\22-05-09 (10.05 PM)\`
- `video.mp4`, `notes.md` (start here), `frames\` (still pictures, `MARK_...` are the marked moments)
- `Videos\Recordings\latest.txt` holds the path of the newest recording.

It stops by itself when the drive has under 2 GB left. Add `--no-mic` to leave the microphone out.

## Build

`blood build recorder.main --opt z --lto full -o recorder.exe`

Use a short folder path: with long paths Blood 0.0.30 fails on Windows with `errno 2`.
`tools/gen.py` is only for developers. It copies exact values from the Windows SDK into `winconst.blood`.

## Always on

Copy the built program to `%USERPROFILE%\bin\screen-recorder-in-blood-language.exe`, then run `setup.ps1`. It starts the recorder with Windows and pins `Videos\Recordings` in File Explorer. While waiting it uses about 1 MB of RAM and no processor time. After each recording a fresh copy takes over, which hands all the video memory back.
