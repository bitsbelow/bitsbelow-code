# Your laptop finds new Python jobs while you sleep

Code from the BitsBelow video **"Your Laptop Finds New Python Jobs While You Sleep (Free Local AI)"**: https://youtu.be/Qc6dP3Wl39Y

Every run, `briefing.py`:
1. asks the free [Himalayas jobs API](https://himalayas.app/docs/openapi.json) for the newest remote Python jobs (no API key needed as of December 2026),
2. keeps only the jobs it hasn't seen before (`seen.json`),
3. asks a local AI ([Ollama](https://ollama.com) with `gemma3`) to write a short morning briefing from `about_me.txt`, `todo.txt` and the new jobs,
4. saves the briefing and all job links in `briefings/<date>.txt`.

## Run it

You need Python 3 (no extra packages) and Ollama.

```
ollama pull gemma3
python3 briefing.py        # on Windows: python briefing.py
```

Edit `about_me.txt` and `todo.txt` first: they are examples.

## Run it every morning

- **Linux:** `crontab -e` and add the line from `crontab.txt` (with your own path). cron only runs while the computer is on and awake.
- **Mac:** the same crontab line works, but Apple recommends launchd for timed jobs. Either way, the Mac must be awake at 7:00 for cron to run.
- **Windows:** Task Scheduler → Create Basic Task → Daily → 7:00 → Start a program → `python`, argument `C:\path\to\briefing.py`, "Start in" = this folder.

## Good to know

- The AI picks jobs only from the list it gets, and the prompt tells it never to invent jobs. Check the links in the saved file anyway.
- Job links come straight from Himalayas (himalayas.app).
