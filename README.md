# Telegram bot with access to school diary.

## A fully functional telegram bot written in python with aiogram and schoolmospy libraries, helps you check schedule and homework right in telegram client.

Libraries:
  - [aiogram](`https://pypi.org/project/aiogram/`) - to work with telegram api
  - [schoolmospy](`https://pypi.org/project/schoolmospy/`) - to work with school.mos.ru api.

Dependencies:
  ```python```

How to install:
  - 1 - clone repository via git: ```git clone https://github.com/nginxleafs/mosru_schedule_bot.git``` or download from website.
  - 2 - open cloned repository: ```cd mosru_schedule_bot``` or extract it.
  - 3 - specify required data in .env. IMPORTANT: this won't work without environment variables in .env.
  - 3 - create virtual environment: ```python -m venv .venv```.
  - 4 - activate venv:
    - Windows: ```. .\.venv\Scripts\Activate.ps1```.
    - Linux: ```. .venv/bin/activate```
  - 5 - run: ```python src/main.py```.

Other info:
  - You can run the bot with Docker: ```docker build -t mosru_bot .``` and then run it ```docker run mosru_bot```.
  - Since there's no official API for school.mos.ru, I used the schoolmospy library which was made by an enthusiast.
