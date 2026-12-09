# Ten video repos — what each one is for

Reference map, not vendored code. Check each repo's current README and licence
before installing. Most of these are Claude Code skills/tools and need a paid
Claude plan; the ffmpeg + Whisper route in SKILL.md works without them.

| # | Repo | Job in the workflow | Licence (check repo) | Notes |
|---|------|---------------------|----------------------|-------|
| 1 | Ghost Editor — github.com/kurbaitaev/ghost-editor | Raw talking-head take → finished reel, best take per line, caption styles | MIT | Claude Code skill; renders locally |
| 2 | FFmpeg Skill — github.com/donghaozhang/ffmpeg-claude-skill (also kajisho5/ffmpeg-skill) | Cut, trim, reframe, captions, export via ffmpeg tools | MIT | The engine under everything; local, no upload |
| 3 | Claude Shorts — github.com/AgriciDaniel/claude-shorts | Long video → vertical Shorts with animated captions (Remotion) | MIT | Scores moments, snaps cuts to sentence ends |
| 4 | MotionClone — github.com/LPengYang/MotionClone | Copy motion from a reference clip onto a new clip | No licence declared | ICLR 2025 research code, needs GPU; testing only, not commercial |
| 5 | Motion Skills — github.com/iart-ai/motion-skills | Motion graphics, kinetic type, animated titles as code | MIT | Skill packs; no After Effects needed |
| 6 | yt-dlp — github.com/yt-dlp/yt-dlp | Download video/audio from many sites | Unlicense | Own uploads / licensed references only |
| 7 | Whisper — github.com/openai/whisper | Speech-to-text for subtitles and transcripts | MIT | Run locally; check sync at start/middle/end |
| 8 | Awesome Claude Video Skills — github.com/zhuyansen/awesome-claude-video-skills | Curated index of video skills/toolkits | Not declared | A map, not a tool; check each linked repo yourself |
| 9 | Three.js Skills — github.com/cloudai-x/threejs-skills | 3D scenes and WebGL animation | MIT | Only when a video truly needs 3D |
| 10 | HyperFrames — github.com/heygen-com/hyperframes | HTML/CSS → MP4 motion video framework | Apache-2.0 | Titles, explainers, data graphics as code |

## Suggested order

1. Start with ffmpeg + Whisper (free, local, covers slideshow + subtitles).
2. Add Claude Shorts for Shorts, Motion Skills / HyperFrames for titles.
3. Ghost Editor only if recording talking-head videos.
4. Skip MotionClone and Three.js unless a project specifically needs them.
5. Treat any repo that asks for account logins or API keys with care: keys go
   in the tool's own config, never pasted into chat.
