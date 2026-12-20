# Python pitfalls: common mistakes and how to avoid them

Real Python Podcast, episode 315. Christopher Bailey with Christopher Trudeau, PyCoder's Weekly roundup. Published 16 October 2026, runtime 45:44.

Timestamps point into `transcript.txt` in this folder (kept local, not in git). The transcript is machine generated. Every code example below was run on Python 3.13 or Node 22 in this session, and the outputs shown are real.

## The verdict first

Most of the episode is beginner material, and the main segment's theme is the useful part: these mistakes are not bugs in Python. Python did "exactly what you asked it to do" [00:18]. For each mistake the article gives a symptom, the hidden cause and the first thing to check. That three-part framing (symptom, cause, check) is the habit worth keeping, more than any single item.

For this JavaScript course, the comparison table near the end matters most. Three of these traps are worse in JS, and one doesn't exist there.

## The seven mistakes [07:23 to 18:03]

Article: "7 Python Mistakes Beginners Make (and What to Do Instead)" on the KDnuggets blog. Bailey covers it.

### 1. `pip install` worked, but `import` fails

Symptom: `ModuleNotFoundError: No module named 'requests'` right after a successful install, and reinstalling doesn't help.

Cause: two Pythons on the machine. You installed into one and are running the other.

Check: print which interpreter is running.

```python
import sys
print(sys.executable)   # /usr/local/bin/python3
```

Fix: a virtual environment, and install through the interpreter you run.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
python -m pip install requests
```

Trudeau's safety net [11:04]: set `PIP_REQUIRE_VIRTUALENV=true` and pip refuses to install unless a virtual environment is active. The same setting can go in `pip.conf` (macOS and Linux) or `pip.ini` (Windows).

### 2. Your file name hijacks an import

Symptom: `import json` suddenly fails with missing attributes or circular import errors.

Cause: a file called `json.py` (or `random.py`, `csv.py`, `pandas.py`) in your folder is found before the standard library module.

```python
# json.py
import json
print(json.dumps({"a": 1}))
```

Running that on Python 3.13 gives `AttributeError: module 'json' has no attribute 'dumps' (consider renaming '.../json.py' since it has the same name as the standard library module named 'json'...)`. Newer Pythons name the culprit for you.

Fix: rename the file and delete `__pycache__` if the error persists. Trudeau adds that the 2026 Python Language Summit discussed putting the whole standard library under one namespace (something like `import std.json`), which would remove this trap without breaking `import json` [13:17].

### 3. `input()` gives you a string

Symptom: "the math ain't mathing".

```python
age = "16"            # what input() returns when the user types 16
age + 1               # TypeError: can only concatenate str (not "int") to str
"9" > "10"            # True, because strings compare character by character
int("9") > int("10")  # False
```

Fix: convert with `int()` or `float()` as soon as the value comes in. Trudeau: "I screw this one up on the web all the time" because form fields and URL parameters are strings too [15:41].

### 4. Catching an exception and erasing the evidence

`except: pass` hides the error you need to see. Catch the specific exception, and log or re-raise it.

### 5. Changing a list while you loop over it

```python
nums = [1, 2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
nums                              # [1, 2, 3]: one 2 survived
[n for n in [1, 2, 2, 3] if n != 2]   # [1, 3]
```

Removing an item shifts everything left while the loop index keeps going, so the next item is skipped. Build a new list.

### 6. In-place methods return `None`

```python
data = [3, 1, 2]
result = data.sort()
result        # None
data          # [1, 2, 3]
sorted([3, 1, 2])   # [1, 2, 3], returns a new list
```

### 7. `zip()` drops data without warning

```python
list(zip([1, 2, 3], "ab"))              # [(1, 'a'), (2, 'b')]: the 3 is gone
list(zip([1, 2, 3], "ab", strict=True)) # ValueError: zip() argument 2 is shorter than argument 1
```

`strict=True` exists since Python 3.10. The episode didn't name it; I'm adding it because it is the fix.

### The one they forgot: mutable default arguments

Trudeau notes it "probably should have been in that list of seven" [35:22], while covering the functions reference below.

```python
def add(item, bucket=[]):
    bucket.append(item)
    return bucket

add("a")
add("b")      # ['a', 'b']: the same list both times

def add(item, bucket=None):
    bucket = [] if bucket is None else bucket
    bucket.append(item)
    return bucket

add("a")
add("b")      # ['b']
```

The default is created once, when the function is defined, not on every call.

## The same mistakes in JavaScript

Since this repo teaches JavaScript, here is how each one translates. I ran each JS line in Node 22.

| Mistake | Python | JavaScript |
|---|---|---|
| String input used as a number | `"16" + 1` raises `TypeError` | `"16" + 1` gives `"161"` with no error. Worse |
| Comparing numeric strings | `"9" > "10"` is `True` | Also `true`. Same trap |
| Sorting | `list.sort()` returns `None` | `arr.sort()` returns the same array, mutated. And `[10, 9, 1].sort()` gives `[1, 10, 9]` because the default sort compares as text. Use `arr.sort((a, b) => a - b)` |
| Removing while looping | Skips items | `forEach` with `splice` skips items the same way. Use `filter` |
| Swallowed errors | `except: pass` | `catch {}`. Same trap |
| Mutable default argument | Shared between calls | Doesn't exist: JS evaluates default parameters on every call |
| `zip` truncating | Silent unless `strict=True` | No built-in `zip` |

## The rest of the roundup, briefly

**Releases** [02:05]. Python 3.15.0 was waiting on an RC3 after last-minute fixes to lazy imports. The show notes link the "Python 3.15.0 (final) is here!" announcement, so it shipped by the time the episode went out. Security releases went out for 3.10.22, 3.11.17, 3.12.15, 3.13.16 and 3.14.8; 3.10.22 is the last release of 3.10 because that version reached end of life.

**PEPs** [03:30]:

* PEP 823 and PEP 824 propose None-aware operators, for example `person?.name`, which gives `None` instead of an error when `person` is `None`. Trudeau likes the idea but says `??=` gives him "flashbacks to Perl".
* PEP 845 proposes a leading dot in `match` case patterns to reach attributes.
* PEP 846 proposes docstrings for type aliases.
* PEP 848 proposes a generational incremental garbage collector for large heaps, which would sit alongside the current one this time. Trudeau thinks it is aimed at 3.16.

**Elections** [06:12]. The PSF board and the first Python Packaging Council results were posted in mid September. The council is split into two cohorts so that only half of it turns over each year.

**An Effective Python Development Environment** (Martin Breuss, Real Python) [18:03]. A map of choices: an editor (VS Code, PyCharm, Thonny for beginners, Vim or Emacs), the terminal, uv for Python and packages, linters, and a REPL or notebook. Both hosts hesitated over recommending uv to beginners. Trudeau wants beginners to learn plain pip first, because it ships with Python and every tutorial on the web uses it [19:04]. Bailey also raises the open question of what happens to uv now that its parent company has been bought.

**Creating Temporary Files in Python** (Trey Hunner) [21:37]. Use temp files to write a new version of a file safely before replacing the old one, or in tests.

```python
import tempfile

with tempfile.NamedTemporaryFile("w", delete_on_close=False) as fh:
    fh.write("hi")
    fh.close()          # file still exists, so another process can open fh.name
# file deleted here

with tempfile.TemporaryDirectory() as d:
    ...                 # whole directory deleted on exit
```

`delete_on_close=False` needs Python 3.12 or later. Trudeau's advice: plain `TemporaryFile` has no file name and there is little reason to use it now.

**Five design patterns in a habit tracker** (Bob Belderbos) [26:02]. A Django and HTMX app called commitgraph. The thread through all five: when logic doesn't need the database, fetch plain values and do the work in plain Python, so it can be tested without Django. The pattern I'd steal is the weekly schedule stored as a seven-bit integer:

```python
MON, TUE, WED, THU, FRI, SAT, SUN = (1 << i for i in range(7))
MWF = MON | WED | FRI     # 0b10101
bool(MWF & WED)           # True
bool(MWF & TUE)           # False
```

No strings and no join table. Trudeau's caution [30:34]: logic piles up on Django model objects until one becomes a "god object", and the larger the app, the more of it should move out. He likes that Bob's article reads as "this worked in this case" rather than "always do this".

**Functions: A Complete Reference** (Rodrigo Girão Serrão) [33:43]. A long reference you can dip into. The piece Trudeau says he had never used:

```python
def f(a, /, b, *, c):
    ...
f(1, 2, c=3)      # ok
f(1, b=2, c=3)    # ok
f(a=1, b=2, c=3)  # TypeError: a is positional-only
```

Parameters left of `/` are positional only (Python 3.8 and later); parameters right of `*` are keyword only, which is typical for configuration options.

**Pyxel Code Maker** [36:50]. A browser playground for the Pyxel retro game engine (16 colors, four sound channels, MIT license, by Takashi Kitao). It has a code pane and a run pane, a resource editor, and a showcase of over 200 games you can open as source.

**pyfastlogging** [39:38]. A thin Python wrapper over a Rust logging crate. The project's benchmark shows Python's logger at 29 seconds against 0.2 seconds for the Rust crate, but Trudeau points out it doesn't say how many log writes that is. It supports console colors, file rotation and compression, encrypted TCP, syslog, the Windows event log, callbacks, and JSON, XML or YAML config. His point: wrapping a well-maintained Rust library takes little code with PyO3, so there is little for the wrapper's author to maintain.

## What we should take from this

1. **Debug with symptom, cause, check.** Before changing code, write down what you saw, what could cause it, and the one thing that would confirm it. Trudeau's macOS profiler story in episode 322 is the same habit at a higher level. Cost: about a minute per bug, and it stops you from reinstalling the same package five times.
2. **Convert input at the boundary.** Turn form fields, URL parameters and `input()` values into numbers as soon as they arrive. In JS this matters more than in Python, because `"16" + 1` doesn't even raise an error.
3. **Turn on the strict options.** `zip(..., strict=True)` in Python, `PIP_REQUIRE_VIRTUALENV=true` in your shell, and a numeric compare function for JS `sort`. Each one turns a silent mistake into a loud one.
4. **Don't mutate what you're looping over.** Use `filter` in JS or a list comprehension in Python.
5. **For the JS course specifically,** the comparison table could become a lesson sidebar for learners who know some Python. That's a suggestion I haven't checked against the syllabus.

## Things I could not confirm

* The KDnuggets article's author. The audio sounds like "Nala Davies".
* Spellings of the election winners' names, which came from audio only, so I left them out of the notes. The transcript has them as heard.
* The live course instructor's name for the "How to Use Python" course. The audio sounds like "Joseph Peart".
* A cross-episode note: Leodanis Pozo Ramos is named in this episode as a Real Python author. That is probably the "Lea Adonis" credited with the refactoring tutorial in episode 322, but I haven't confirmed it.
