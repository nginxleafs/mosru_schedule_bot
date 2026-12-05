<h1 align="center">School diary telegram bot</h1>

<p align="center">
  <img src="https://img.shields.io/github/repo-size/nginxleafs/mosru_schedule_bot" alt="Repository size">
  <img src="https://img.shields.io/github/license/nginxleafs/mosru_schedule_bot">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/aiogram-3.x-2CA5E0?logo=telegram&logoColor=white" alt="aiogram">
</p>

<p align="center">
  A fully functional telegram bot written in python with aiogram and schoolmospy libraries, helps you check schedule and homework right in telegram client.
</p>

## Libraries
  [`aiogram`](https://pypi.org/project/aiogram/) - working with telegram API
  [`schoolmospy`](https://pypi.org/project/schoolmospy/) - working with school.mos.ru API


## How to install
  Install [`Python`](https://www.python.org/downloads/) and [`Just`](https://crates.io/crates/just), and then:
  ```bash
  git clone https://github.com/nginxleafs/mosru_schedule_bot.git 
  cd mosru_schedule_bot
  just run
```
  You can also run it in docker container:
  ```bash
  docker build -t mosru_schedule_bot
  docker run mosru_schedule_bot
```


