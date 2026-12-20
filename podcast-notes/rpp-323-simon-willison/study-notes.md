# Simon Willison on evolving skills for AI-assisted Python development

Real Python Podcast, episode 323. Host Christopher Bailey, guest Simon Willison. Published 18 December 2026, runtime 1:17:20. Recorded around 7 December (Simon says he is on day seven of his Advent calendar).

Timestamps below point into `transcript.txt` in this folder. That transcript is machine generated (see "How the transcript was made" at the end), so check any exact quote against the audio before you repeat it in public.

## The verdict first

Simon's method is less about prompts and more about the project the agent walks into. He spends his effort in three places: before the agent starts (a template, a README he writes himself, a spec from a voice conversation), on making the agent prove its work (videos and live preview links in every pull request), and on keeping enough understanding in his own head to make the next decision. Everything in between he hands over.

For us the cheapest wins are README first and proof per change. The template habit pays only if we start new projects often.

## How he actually works, step by step

### 1. Every project starts from a cookiecutter template [23:15 to 30:49]

Agents "are shockingly good at following existing conventions", so a project in good shape gets better output than a messy one. His templates hold very little:

* a `tests/` folder with one `assert 1 + 1 == 2` test
* `pyproject.toml`
* GitHub Actions workflows
* an Apache license

He keeps three of them: Python library, Datasette plugin, LLM plugin. Almost everything he builds fits one.

The point is that the agent sees a working test suite and CI on minute one, so it writes tests and keeps CI green without being told.

### 2. He writes the README, the agent writes the code [24:53]

Template, then a README in his own words, then "implement the software based on the readme" in Claude Code. He says that gets him about 90% of the way. He admits one unfair advantage: all his projects share one shape and sit in the training data.

### 3. Specs come from a dog walk, not a spec framework [28:24 to 30:16]

This is his informal version of spec driven development:

1. One hour walking the dog with AirPods in, using a chatbot's voice mode. Ordinary chat, not a Claude Code session.
2. He has it read GitHub repos first ("familiarize yourself with those software projects") and look up library options while they talk.
3. When he wants it to find gaps he says something like "ask me questions that might bring out the things we haven't talked about yet". He has not tried the popular "Grill Me" skill; this one line does the same job for him.
4. At the end: "write me a markdown file I can paste into my agent". That file goes straight to the coding agent.

### 4. He skips the AGENTS.md and skills scaffolding [25:57]

"I've never been a huge fan of agents.md and skills." His reason is specific to him: he teaches people, so he wants the default experience everyone else gets. He also says the best models already know the old prompt engineering tricks, and in Python they will open `site-packages` on their own to read a dependency's source.

### 5. The agent has to prove what it built [11:01 to 12:46]

The problem he names: "the agent builds you something, now you need to prove that it built the right thing."

His answer is the new video feature in shot-scraper. A YAML file describes a browser session (go to this page, click this link, wait three seconds, show a banner). Running `uvx shot-scraper video --help` prints the YAML format in enough detail for an agent to learn it. So he tells the agent to read that help, then record a demo of the feature it just built. He gets a roughly 45 second MP4 and attaches it to the pull request. Because the demo is YAML he can edit it by hand.

### 6. Free preview links for every pull request [16:52 to 17:50]

Datasette Lite runs his whole server side Python app in the browser through Pyodide, with service workers and web workers. Adding `?install=datasette-charts` to the URL installs a plugin. Since it costs nothing to serve, every issue or PR can carry a link to "this exact version loaded from GitHub against this plugin with this test data". Server side previews for 100 PRs would have cost real money.

The same move protects him from AI crawlers: static files on a CDN cannot run up a $10,000 bill or fall over [15:17 to 16:03].

### 7. Plan first so review is a comparison, not an investigation [58:56 to 59:40]

Reviewing 10,000 lines of mystery code is the expensive part. If you agreed the plan before the agent started, the review becomes "does this match the model in my head?", which is far faster.

### 8. Delegate like a manager, minus the people management [38:13 to 39:52]

What carries over from managing engineers: break the work into pieces that can run in parallel, make sure the worker shares the goal, give it all the information it needs, and cut off the wrong paths in advance. What does not carry over: career growth, giving people room to fail. He still advises against being rude to agents, partly because results can get worse and partly because the habit leaks into how you treat people.

### 9. Pick tasks by review cost and by stakes [33:40 to 35:38]

Two starting points he recommends:

* Work you "could do with your eyes closed", such as Django admin customization. Review is cheap because you already know what correct looks like.
* A game project, because a bug in a game only you play hurts nobody. That is where you can try full vibe coding.

### 10. Use the agent to teach you the code [01:00:26 to 01:01:22]

"One of the things the agents are best at is explaining code." He has had agents produce pages that are a few lines of code plus an essay explaining them, and interactive demos. His open question: how to get agents to both show they did the right thing and move enough understanding into your head.

## Tools he named

| Tool | What he uses it for | Time |
|---|---|---|
| LLM (his CLI and Python library) | One interface to 100+ model plugins: Anthropic, Gemini, OpenRouter, local Qwen. Datasette's AI features route through it | 08:06 |
| shot-scraper | Screenshots, JavaScript scraping, and now YAML scripted demo videos | 11:01 |
| Datasette Lite + Pyodide | Python web app running fully client side; free PR previews | 14:31 |
| Claude Code and OpenAI Codex | His main coding agents. "Almost indistinguishable"; features cross over within weeks | 31:29 |
| Google Antigravity (Gemini) | Gemini takes audio and video input, which the others "still don't really have" | 31:39 |
| ChatGPT Pro | Default research assistant. "More skeptical than I am" about weak sources | 47:21 |
| Claude with FFmpeg | Builds a 16 frame grid image from a video so it can "watch" it | 13:16 |

Budget advice: pay the $20 a month for one provider. The free tiers "cut you off before you've really got into the meat of things" [31:14].

## Skills that still matter, in his words

* **Software engineering at small and large scale.** Release management, backwards compatibility, when to tell people things. He puts the learning time at about 15 years in a professional setting [40:33].
* **The non-language knowledge.** Web server versus web application, certificates, how browsers work, Tailscale. Example: browser microphone access needs HTTPS, which drags in certificates [43:07].
* **Being able to explain your code.** "Oh, I don't know, I'll ask Claude, is not the professional answer to that question" [45:12].
* **Lots of finished projects.** He would hire the person who built five CRMs, two of them rubbish, over someone who has built none [42:34].
* **Curiosity.** Bailey's point, which Simon agrees with: people who never ask why something worked end up with a toy in a closet [44:39].

His analogies for why experts stay employed: you would rent a plumbing robot from someone with 15 years of plumbing, not two months of "vibe plumbing", and pilots use autopilot for 90% of a flight but you still want a pilot [40:48 to 41:48].

## What it costs him (he is candid about this)

* **A real bug from vibe coding.** His browser strategy game synced multiplayer over audio "modem noises" between two phones. It worked, and gave his wife tinnitus for three days [34:45 to 35:33].
* **Losing the thread on his own projects.** Some low value projects he vibe coded past the point of understanding, "which means I'm not gonna make good decisions" about what to add next [01:01:55].
* **"AI mania".** After Claude Fable 5.2 shipped he lost sleep feeling that any moment his agents were idle was wasted. So far it has subsided each time. Walking the dog and photographing birds and seals help [56:33 to 57:57].
* **"Deep Blue".** A term coined with Adam on the Oxide and Friends podcast in January for the malaise of watching models do what you do. His own lost edge: fast prototyping used to be his selling point and now anyone can do it [52:18 to 54:01].
* **Everything feels harder.** The model does the easy tasks in 30 seconds, so only hard work is left. Tiring, but it is why he does not feel obsolete [55:32].
* **Credibility.** 20 years of blogging built trust he will not spend on an AI written post. Anyone can now "slop out" an essay, so your own work has to be clearly better [49:34 to 50:21].

Wider costs raised in the episode: Stack Overflow is down to about 800 questions a month (the show notes chart says 207,169 a month in 2014), responsible disclosure is breaking because the rumor of a patch is enough for a model to find the hole [07:00], and mathematicians face proofs nobody can follow [54:16].

## What we should take from this

Ranked by payoff for the effort.

1. **README before code.** Write the README or lesson outline in our own words first, then ask the agent to build from it. Cost: 20 minutes of writing per project. This is the habit he credits with 90%.
2. **One proof artifact per change.** For this course site that means a screenshot or short recording of the changed lesson page in every commit or PR. shot-scraper does it in one line (`uvx shot-scraper https://... -o lesson.png`), and Playwright is already in this environment. Cost: setting it up once.
3. **Plan, then generate, then review against the plan.** Keep the plan in a markdown file next to the work so the review has something to compare to.
4. **Voice mode for the fuzzy stage.** Use it when the idea is not clear yet. Finish every session with "write me a markdown spec I can paste into my agent" and "what haven't we talked about yet?".
5. **A starter template, only if we repeat a project shape.** If we start a lesson, an R package or a Python tool more than once a month, a cookiecutter with tests and CI pays back within a few uses. Otherwise skip it.
6. **Keep a stakes rule.** Full vibe coding only where a bug hurts nobody. Anything other people rely on, we must be able to explain line by line.

Where I would not copy him: his case against AGENTS.md and skills rests on his job as an independent researcher who demos the default setup. We are not in that position. Skills that hold our own taste (house style, prose rules, review checklists) are things the model cannot already know, so they earn their place. Scaffolding that repeats general best practice probably does not.

## Things I could not confirm

* Exact wording. Whisper mishears names; I fixed the ones I could spot (Datasette, Pyodide, OpenRouter, Qwen, Claude Code, shot-scraper, NICAR, pyproject.toml), but there may be others.
* The term Simon forgot for the frame grid image [13:42]. "Contact sheet" is the usual word; he did not say it.

## How the transcript was made

The plan was to pull YouTube's captions with the `youtube-transcript-api` Python library (`tools/get_transcript.py`). From this cloud container YouTube answered with an IP block, `yt-dlp` got HTTP 429 and 403, and realpython.com's episode page sat behind a Cloudflare check. The podcast RSS feed was reachable, so the fallback was:

1. Read `https://realpython.com/podcasts/rpp/feed` and take episode 323's MP3 (75 MB).
2. Decode to 16 kHz mono PCM with `ffmpeg -ac 1 -ar 16000 -f s16le`.
3. Transcribe locally with `faster-whisper`, model `small.en`, int8 on 4 CPU threads, with an initial prompt listing names like Datasette and Pyodide (`tools/transcribe.py`). That took about 11 minutes for 77 minutes of audio.
4. Fix misheard names with `sed`.

On a home connection `get_transcript.py` should work directly:

```bash
pip install youtube-transcript-api
python tools/get_transcript.py fWMHX7SPXXQ transcript.txt
```

The YouTube video ID for this episode is `fWMHX7SPXXQ`. The Whisper route needs `pip install faster-whisper` and ffmpeg.
