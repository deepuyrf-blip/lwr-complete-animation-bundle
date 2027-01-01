# World Building · AI guide

**Learn With Raunak / Workshop 04 / Static Blender set**

Works best in Blender. Blender 4.5 or newer for the editable blockout. The scenic cover shows the intended mood. The set is a scale and layout study.

## ChatGPT or any text assistant

1. Extract the whole ZIP. In the top folder double-click **Open Me.html**. Enter your idea or keep the example. Choose **Copy full prompt**.
2. Start a new conversation in ChatGPT or another assistant. Click the message box, paste with Ctrl + V (⌘ + V on Mac) and send. The message already includes the skill.
3. If copying is blocked, open **01 - AI → 1 - Paste in new chat.txt**. Select all, copy and paste the text into a new conversation. This file uses the sample brief.
4. Compare the reply with **03 - Guides → AI Guide.pdf**, page 2. Open **02 - Practice → Beacon.blend**. Test one decision. Choose **Copy feedback prompt** in Open Me.html or use the text from **01 - AI → 2 - Paste for feedback.txt** in the same chat.

If your assistant supports skill files, go to **01 - AI → Optional agent**. Attach **lws-world-building/SKILL.md** to your conversation or import the **lws-world-building** folder into your agent’s skills area. Open **First prompt.txt** from Optional agent and paste its contents into the message box. Skip this setup if you used the combined prompt.

## First message with the skill attached

> Use the attached World Building skill. Stage a keeper carrying a 0.90 m wide case through two crates towards a lighthouse. Check the gap from a walking view and a high survey view. Give dimensions in metres.

**Expected result**  
 A measured plan of the path, two camera checks and a list of details to add after the route works.

## An agent with skill support

For an agent that supports SKILL.md, give it the **lws-world-building** folder. If it requests a ZIP, compress that folder by itself. For a project-based agent, place the folder in its documented skills directory and reopen the project if needed. Ask it to use **lws-world-building** with your own brief. If it does not recognize the skill, paste the combined prompt instead.

In a new conversation supply the instructions again unless your app already has them. A file attachment gives context for the task. It does not train the AI. Keep private files out of the conversation. An AI subscription or tool access is separate from this kit.

[Read the step-by-step handbook](../Studio%20handbook.html) · [Five review prompts](Handbook/Five%20passes.md) · [Review log](../../02%20-%20Practice/Worksheets/Review%20log.csv) · [AI captions](Handbook/AI%20captions.md)

## Which files to use

Read **AI Guide.pdf** for the instructions and sample table. To read in a text editor or Obsidian, open **Start Here.md**. Use **03 - Guides → Lessons.html** for the interactive lesson. Export any notes before closing the page. You can record the changes and results in **02 - Practice → Worksheets → Practice.csv**.

## Apply the result

Open Beacon.blend. Move Scale guide from Y -1 to Y 5 at X 0.60 and Z 0.07. Compare Arrival with Survey. Save a separate copy before moving crates. Beacon.py is optional.

The lesson works offline. A text chat can plan the shot. Editing a scene requires Blender access or your own manual changes. Work on a copy. The cover is an illustration of the idea.

## If the first answer misses

> Recalculate the clearance with the case centred at X 0.30 m. Keep the pier and tower fixed. Include both inner faces, case edges and the smallest remaining gap.

Check the carried case as well as the figure at the tightest gap. Look for clearance beside the straps, solid foot contact and an unobstructed destination.

[Worked example](Worked%20example.md) · [Skill file](../../01%20-%20AI/Optional%20agent/lws-world-building/SKILL.md) · [Lessons](../Lessons.html)
