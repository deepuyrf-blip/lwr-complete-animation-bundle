# Ask your assistant for captions

Use the final recording and locked picture. A script alone has no exact speaking times. If the assistant cannot inspect audio, supply timestamps or ask for a rough draft to time manually. Captions are optional for silent exercises.

## Paste this request

> Make UTF-8 SubRip captions for my final video. Use only the supplied speech and relevant sounds. Keep the original language and names. Use at most two short lines per cue. Break at natural phrases. Number from 1 and leave a blank line between cues. Use hours, minutes, seconds and comma milliseconds. Keep starts increasing, ends after starts and no overlaps. If audio or timing is missing, tell me and label the draft approximate. Return plain SRT without a code fence when ready.

Paste your timed transcript after that message or attach media if supported. Check spelling, names, prices and units against the audio. Save the text in a plain text editor as **captions.srt**, encoded in UTF-8. On Windows choose All files to avoid an extra .txt extension.

## See the format

    1
    00:00:00,000 --> 00:00:01,800
    Will the case fit?

Open **Caption sample.srt** for the complete formatting exercise. These are invented practice lines for this topic, not a transcript. Match the timing to your own clip. The World Building example imagines a short walkthrough of a still set.

## Test the timing

If frame 1 starts at zero, frame 25 at 24 fps begins at 1.000 s. To find a frame’s start subtract the starting frame, then divide by fps. A cue ending after frame 24 may end at 00:00:01,000.

Load the SRT as subtitles in your player. Watch once muted and once with sound. Check that a cue does not reveal a punchline early. Ask the assistant to split a crowded cue at a pause, then replay that section. If the words drift progressively later, check the edit version and frame rate before moving all the cues.
