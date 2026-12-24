import datetime
import json
import pathlib
import urllib.request

JOBS_URL = ("https://himalayas.app/jobs/api/search"
            "?q=python&seniority=Entry-level,Mid-level&worldwide=true&ai_training=hide&sort=recent")
OLLAMA_URL = "http://localhost:11434/api/generate"
FOLDER = pathlib.Path(__file__).parent   # cron starts in your home folder, so use full paths


def get_jobs():
    with urllib.request.urlopen(JOBS_URL, timeout=30) as r:
        return json.load(r)["jobs"]


def only_new(jobs):
    seen_file = FOLDER / "seen.json"
    seen = set(json.loads(seen_file.read_text())) if seen_file.exists() else set()
    new = [job for job in jobs if job["guid"] not in seen]
    seen_file.write_text(json.dumps(sorted(seen | {job["guid"] for job in jobs})))
    return new


def read_file(name):
    return (FOLDER / name).read_text().strip()


def ask_ai(prompt):
    data = json.dumps({"model": "gemma3", "prompt": prompt, "stream": False}).encode()
    req = urllib.request.Request(OLLAMA_URL, data=data)
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)["response"]


def log(message):
    with open(FOLDER / "briefing.log", "a") as f:
        f.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M} {message}\n")


def main():
    log("started")
    try:
        jobs = only_new(get_jobs())
    except Exception as e:
        jobs = []
        log(f"jobs failed: {e}")
    log(f"{len(jobs)} new jobs")

    job_list = "\n".join(f"{i}. {j['title']} at {j['companyName']} "
                         f"({', '.join(j['locationRestrictions']) or 'anywhere'})"
                         for i, j in enumerate(jobs, 1))
    prompt = (f"About me: {read_file('about_me.txt')}\n"
              f"My to-do list:\n{read_file('todo.txt')}\n"
              f"New job listings:\n{job_list or 'none today'}\n"
              "Write my morning briefing in under 100 words, as plain text without markdown. "
              "The first sentence must be my most important task. "
              + (f"Then pick the {min(3, len(jobs))} job listing(s) that fit me best, one line each: the job and a short reason. "
                 "Only use the listings above, never invent jobs. " if jobs
                 else "There are no new jobs today: say that in one sentence and name no jobs. ")
              + "Reply with the briefing only, no introduction.")
    briefing = ask_ai(prompt)

    links = "\n".join(f"{i}. {j['title']}: {j['applicationLink']}" for i, j in enumerate(jobs, 1))
    text = f"{briefing}\n\nNew jobs (source: Himalayas, himalayas.app):\n{links or 'none today'}\n"
    filename = FOLDER / "briefings" / f"{datetime.date.today()}.txt"
    filename.write_text(text)
    log(f"saved {filename.name}")
    print(f"{briefing}\n\n{len(jobs)} new job{'s' if len(jobs) != 1 else ''} (source: Himalayas, himalayas.app). "
          f"All links saved in briefings/{filename.name}")


if __name__ == "__main__":
    main()
