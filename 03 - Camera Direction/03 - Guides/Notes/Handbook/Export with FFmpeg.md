# Make and check an MP4

This optional example assumes FFmpeg with libx264, FFprobe and a terminal. Get the tools through ffmpeg.org or a trusted package manager. Run **ffmpeg -version** and **ffprobe -version** to check availability. If the terminal is unfamiliar, use your video editor’s image sequence import and export an H.264 MP4 at the same frame rate.

## 1   Assemble the frames

Open a terminal in the folder containing shot_0001.png and the rest of the numbered images. On Windows open that folder in Explorer and choose Open in Terminal. Use the following as one line in PowerShell, macOS Terminal or a Linux shell. Replace 24 if your project uses a different rate.

    ffmpeg -n -framerate 24 -start_number 1 -i "shot_%04d.png" -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart "silent.mp4"

**-n** refuses to overwrite a file. Use a fresh output name for another take. **%04d** reads four-digit numbers. Keep an unbroken sequence, identical image sizes and even width and height. The output here is silent.

## 2   Add an optional voice track

Use a recording you own. Trim or pad the recording in your editor to match the picture first and save it as voice.wav. Keep the working files in one folder.

    ffmpeg -n -i "silent.mp4" -i "voice.wav" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart "final.mp4"

## 3   Inspect the delivery

    ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate:format=duration "final.mp4"

For a silent version substitute silent.mp4. Check the duration against frame count divided by fps. Play the start and end, then listen for distortion and check one sync point. Keep captions.srt separate for a selectable subtitle track where supported. The commands above do not burn captions into the picture.
