# Animation bundle install kaise karein

## 1. Bundle download karein

[Original bundle ZIP](https://github.com/deepuyrf-blip/lwr-complete-animation-bundle/releases/download/v1.0/LWR-Complete-Animation-Bundle.zip) download karke **Extract All** karein. Extracted folder mein `00 - START HERE.html` ko browser mein kholein. Guides aur practice files use karne ke liye AI skill install karna zaroori nahi hai.

Git se lena ho to pehle [Git LFS](https://git-lfs.com/) install karein, phir:

```sh
git lfs install
git clone https://github.com/deepuyrf-blip/lwr-complete-animation-bundle.git
cd lwr-complete-animation-bundle
git lfs pull
```

Git LFS bade Blender project ke liye hai. Upar diya original release ZIP use karne par Git LFS ki zaroorat nahi hai.

## 2. AI skills install karein

Modules `01` se `06` tak har module mein `01 - AI/Optional agent/` kholein. Iske andar ka poora `lws-...` folder copy karein, sirf `SKILL.md` nahi. Jitni skills chahiye utne folders copy karein.

| App | Folder kahan paste karein | Story Hooks install hone ke baad |
| --- | --- | --- |
| OpenCode | `~/.config/opencode/skills/` | `~/.config/opencode/skills/lws-story-hooks/SKILL.md` |
| Claude Code | `~/.claude/skills/` | `~/.claude/skills/lws-story-hooks/SKILL.md` |

`~` aapka home folder hai. `skills` folder nahi hai to bana lein. `07 - The Mill` example project hai; ise skills folder mein copy karne ki zaroorat nahi hai.

## 3. Check karein

Naya session kholein. OpenCode mein likhein: **“Use the lws-story-hooks skill to plan a silent 20-second animation.”** Claude Code mein `/lws-story-hooks` type karein. Skill na mile to upar wali example path se compare karein: `SKILL.md` se pehle do nested `lws-story-hooks` folders nahi hone chahiye.
