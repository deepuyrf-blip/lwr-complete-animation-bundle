# Character Acting · AI guide

**Learn With Raunak / Workshop 02 / Starter pose**

Works best in Blender. Blender 4.5 or newer for the editable proxy. You animate the pose using the 16 markers. The cover puppet is illustrative.

## ChatGPT or any text assistant

1. Extract the whole ZIP. In the top folder double-click **Open Me.html**. Enter your idea or keep the example. Choose **Copy full prompt**.
2. Start a new conversation in ChatGPT or another assistant. Click the message box, paste with Ctrl + V (⌘ + V on Mac) and send. The message already includes the skill.
3. If copying is blocked, open **01 - AI → 1 - Paste in new chat.txt**. Select all, copy and paste the text into a new conversation. This file uses the sample brief.
4. Compare the reply with **03 - Guides → AI Guide.pdf**, page 2. Open **02 - Practice → Parcel.blend**. Test one decision. Choose **Copy feedback prompt** in Open Me.html or use the text from **01 - AI → 2 - Paste for feedback.txt** in the same chat.

If your assistant supports skill files, go to **01 - AI → Optional agent**. Attach **lws-character-acting/SKILL.md** to your conversation or import the **lws-character-acting** folder into your agent’s skills area. Open **First prompt.txt** from Optional agent and paste its contents into the message box. Skip this setup if you used the combined prompt.

## First message with the skill attached

> Use the attached Character Acting skill. A courier hears a tiny knock from a parcel just after lifting it. Plan a silent four-second performance at 24 fps. End with the courier putting an ear to the box.

**Expected result**  
 A 96-frame exposure sheet with gaze, contact, weight shifts and an ending hold.

## An agent with skill support

For an agent that supports SKILL.md, give it the **lws-character-acting** folder. If it requests a ZIP, compress that folder by itself. For a project-based agent, place the folder in its documented skills directory and reopen the project if needed. Ask it to use **lws-character-acting** with your own brief. If it does not recognize the skill, paste the combined prompt instead.

In a new conversation supply the instructions again unless your app already has them. A file attachment gives context for the task. It does not train the AI. Keep private files out of the conversation. An AI subscription or tool access is separate from this kit.

[Read the step-by-step handbook](../Studio%20handbook.html) · [Five review prompts](Handbook/Five%20passes.md) · [Review log](../../02%20-%20Practice/Worksheets/Review%20log.csv) · [AI captions](Handbook/AI%20captions.md)

## Which files to use

Read **AI Guide.pdf** for the instructions and sample table. To read in a text editor or Obsidian, open **Start Here.md**. Use **03 - Guides → Lessons.html** for the interactive lesson. Export any notes before closing the page. You can record the changes and results in **02 - Practice → Worksheets → Practice.csv**.

## Apply the result

Open a copy of Parcel.blend. Follow Exposure.csv and add the parcel movement on 38, the eye response on 40 and the head response on 43. Scrub the three keys at half speed.

The lesson works offline. A text chat can plan the shot. Editing a scene requires Blender access or your own manual changes. Work on a copy. The cover is an illustration of the idea.

## If the first answer misses

> Hold the knock at frame 38. Revise only the gaze, head and chest offsets. Name the exact frames and show which contact stays planted.

Hide the face for one pass. The glove should stay against the moving parcel until release, and the torso should still communicate the decision.

[Worked example](Worked%20example.md) · [Skill file](../../01%20-%20AI/Optional%20agent/lws-character-acting/SKILL.md) · [Lessons](../Lessons.html)
