# Camera Direction · AI guide

**Learn With Raunak / Workshop 03 / Animated camera**

Works best in Blender. Blender 4.5 or newer for the animated camera study. The practice set uses a token, a slot and an aim target.

## ChatGPT or any text assistant

1. Extract the whole ZIP. In the top folder double-click **Open Me.html**. Enter your idea or keep the example. Choose **Copy full prompt**.
2. Start a new conversation in ChatGPT or another assistant. Click the message box, paste with Ctrl + V (⌘ + V on Mac) and send. The message already includes the skill.
3. If copying is blocked, open **01 - AI → 1 - Paste in new chat.txt**. Select all, copy and paste the text into a new conversation. This file uses the sample brief.
4. Compare the reply with **03 - Guides → AI Guide.pdf**, page 2. Open **02 - Practice → Token.blend**. Test one decision. Choose **Copy feedback prompt** in Open Me.html or use the text from **01 - AI → 2 - Paste for feedback.txt** in the same chat.

If your assistant supports skill files, go to **01 - AI → Optional agent**. Attach **lws-camera-direction/SKILL.md** to your conversation or import the **lws-camera-direction** folder into your agent’s skills area. Open **First prompt.txt** from Optional agent and paste its contents into the message box. Skip this setup if you used the combined prompt.

## First message with the skill attached

> Use the attached Camera Direction skill. Track a brass token sliding right towards a slot. The audience should notice the gap before the fall. Give me a three-second portrait camera plan at 24 fps.

**Expected result**  
 A camera and target key sheet, a reveal cue and a test for whether the move helps.

## An agent with skill support

For an agent that supports SKILL.md, give it the **lws-camera-direction** folder. If it requests a ZIP, compress that folder by itself. For a project-based agent, place the folder in its documented skills directory and reopen the project if needed. Ask it to use **lws-camera-direction** with your own brief. If it does not recognize the skill, paste the combined prompt instead.

In a new conversation supply the instructions again unless your app already has them. A file attachment gives context for the task. It does not train the AI. Keep private files out of the conversation. An AI subscription or tool access is separate from this kit.

[Read the step-by-step handbook](../Studio%20handbook.html) · [Five review prompts](Handbook/Five%20passes.md) · [Review log](../../02%20-%20Practice/Worksheets/Review%20log.csv) · [AI captions](Handbook/AI%20captions.md)

## Which files to use

Read **AI Guide.pdf** for the instructions and sample table. To read in a text editor or Obsidian, open **Start Here.md**. Use **03 - Guides → Lessons.html** for the interactive lesson. Export any notes before closing the page. You can record the changes and results in **02 - Practice → Worksheets → Practice.csv**.

## Apply the result

Open Token.blend and compare frame 30 with Keys.csv. In a copy, bring Aim X back to the token at 0.22 m for that frame. Compare the first clear view of the drop in both versions.

The lesson works offline. A text chat can plan the shot. Editing a scene requires Blender access or your own manual changes. Work on a copy. The cover is an illustration of the idea.

## If the first answer misses

> Keep the prop motion and focal length fixed. Change only the aim lead, then give me a way to measure whether the reveal comes earlier.

Compare the original shot with one centred on the token. Count the readable frames of warning before the token falls.

[Worked example](Worked%20example.md) · [Skill file](../../01%20-%20AI/Optional%20agent/lws-camera-direction/SKILL.md) · [Lessons](../Lessons.html)
