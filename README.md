<div align="center">

# 🕵️‍♂️ LinkedIn Stealth Scraper  
### 🚀 *Automate LinkedIn Jobs & Posts Scraping — Safely, Silently, and at Scale*

![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg?style=for-the-badge&logo=python)
![Selenium](https://img.shields.io/badge/Selenium-Automation-brightgreen.svg?style=for-the-badge&logo=selenium)
![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-LinkedIn-lightgrey.svg?style=for-the-badge&logo=linkedin)
![Status](https://img.shields.io/badge/Status-Active-success.svg?style=for-the-badge)

</div>

---

### 📖 **About the Project**

`LinkedIn Stealth Scraper` is a **powerful yet undetectable automation tool** built with  
**Selenium + undetected-chromedriver** that lets you extract **Jobs** and **Posts** data directly from LinkedIn —  
without triggering detection or losing session control.  

The scraper authenticates using your exported LinkedIn **cookies JSON file**,  
scrolls naturally like a human, and safely stores results as structured JSON.  

🎯 **Core Capabilities**
- 🔍 **Scrape Posts** — fetch author, content, post date, and profile link  
- 💼 **Scrape Jobs** — extract title, company, location, salary, and job type  
- 🧠 **Human-like behavior** — realistic scrolling, randomized delays, JS-click fallbacks  
- 💾 **Auto-save** progress after every scroll or page  
- 🔐 **Login with cookies** — no manual credentials, fully secure session  

> 💡 Ideal for data analysts, automation engineers, and growth professionals who want  
> **real LinkedIn insights without the risk of detection.**

---

## 👨‍💻 About the Author

<div align="center">

### 💼 **Ikram Ul Hassan**  
🚀 *Automation Engineer | Data & Web Scraping Specialist*  
Building intelligent automation that bridges data, efficiency, and innovation.  

🌐 **[GitHub](https://github.com/Ikram-Ul-Hassan)** •  
💼 **[LinkedIn](https://www.linkedin.com/in/ikram-ul-hassan/)** •  
📊 **[Kaggle](https://www.kaggle.com/ikramshah512)** •  
✉️ **[shahikram295@gmail.com](mailto:shahikram295@gmail.com)**  

> *“Automation done right is invisible, efficient, and elegant.”*  

</div>

---

## 🧭 Quick Navigation

- [🚀 About the Project](#-about-the-project)
- [✨ Core Capabilities](#-core-capabilities)
- [👨‍💻 About the Author](#-about-the-author)
- [✨ Features](#-features)
- [🧠 How It Works](#-how-it-works)
- [🧪 Example-Output](#-example-output)
- [📚 Project-Structure](#-project-structure)
- [🧠 Why-This-Project-Matters](#-why-this-project-matters)
- [🧾 License](#-license)

---

## ✨ Features

| Category | Feature Description |
|-----------|---------------------|
| 🧩 **Stealth Automation** | Uses `undetected-chromedriver` with patched navigator properties (no `webdriver` flag, randomized UA, etc.). |
| 🔐 **Secure Login** | Authenticates via **cookies JSON file** — no password input, fully session-based. |
| 📜 **Smart Scrolling** | Simulates human-like scrolls, delays, and random pauses for realistic behavior. |
| 💾 **Auto-Save** | Saves results incrementally after each scroll or page to prevent data loss. |
| 🧰 **Safe Click Logic** | Custom `safe_click()` function handles stale elements, click interceptions, and JS fallbacks. |
| 🔍 **Filtering & Parsing** | Extracts salary, job type, and remote indicators from job cards; filters duplicate posts automatically. |
| 📦 **Modular Structure** | Separated into `driver`, `jobs`, `posts`, and `utils` modules — cleaner, maintainable, reusable. |

---


## 🧠 How It Works

### 🔹 1. Initialize a Stealth Chrome Driver
- Randomly picks a real browser **user-agent**  
- Disables all Chrome automation flags  
- Injects JavaScript to spoof system fingerprints  

### 🔹 2. Log In via Cookies
- Loads your LinkedIn session cookies from a local `.json` file  
- Applies each cookie safely into the browser context  
- Refreshes LinkedIn homepage to validate login

### 🔹 3. Choose Scraping Mode
You’ll be prompted:
What do you want to scrape? (1) Jobs (2) Posts
Depending on your choice:

#### 🧱 Mode 1: Jobs Scraper
- Builds a LinkedIn job search URL using keyword, location, and date range  
- Scrolls the sidebar dynamically until all job cards are loaded  
- Extracts job title, company, posting link, salary (if available), remote status, and posting date  
- Navigates through pages until no “Next Page” button remains  
- Exports to `scraped_jobs.json`

#### 🗞️ Mode 2: Posts Scraper
- Builds a LinkedIn search URL using keyword & date filter  
- Scrolls the main feed and loads new posts using the “See more results” button  
- Extracts author, post content, posting date, and profile link  
- Removes duplicate posts in real time  
- Exports to `scraped_posts.json`

---

## 🧪 Example Output

### `scraped_jobs.json`
```json
[
  {
    "job_title": "Software Engineer",
    "company_name": "Acme Corp",
    "posted_by": "https://www.linkedin.com/company/acme/",
    "job_link": "https://www.linkedin.com/jobs/view/123456/",
    "salary": "135k",
    "job_type": "Full-time",
    "remote": false,
    "location, date and other info": "San Francisco, CA · 3 days ago",
    "scrapped_at": "2025-10-17 12:34:56"
  }
]
```
### `scraped_posts.json`
```json
[
  {
    "author": "Jane Doe",
    "content": "We're hiring a backend engineer...",
    "post_date": "3d",
    "posted_by": "https://www.linkedin.com/in/janedoe/",
    "scrapped_at": "2025-10-17 12:45:00"
  }
]
```

## 🧩 Project Structure

```
linkedin_stealth_scraper/
├─ linkedin_scraper/
│  ├─ driver.py      # Chrome init + cookies login
│  ├─ jobs.py        # Job scraping logic
│  ├─ posts.py       # Posts scraping logic
│  ├─ utils.py       # Safe click, scroll, parsing helpers
│  ├─ main.py        # CLI entry point with user prompts
│  └─ __init__.py
├─ requirements.txt
├─ README.md
└─ .gitignore
```
## 🧠 Why This Project Matters

This project shows how to combine **ethical web automation** with **production-ready modular code** while staying undetectable to LinkedIn’s anti-bot systems.  
Beyond being a coding exercise, it delivers **real-world applications** for automation, business intelligence, and data-driven decision making.

### 🔍 Real Use Cases

1. **📊 Job Market Research & Trend Analysis**
   - Collect thousands of job listings automatically and analyze hiring trends, salary mentions, and role distribution across industries or locations.
   - Build dashboards to monitor how demand for certain roles (e.g., *AI Engineer*, *Marketing Manager*) changes weekly or monthly.

2. **🤝 Lead Generation for Recruiters & Agencies**
   - Extract job posts and author details to identify **hiring managers, recruiters, or HR contacts**.
   - Enrich the data with tools like Lusha or Apollo for outreach campaigns.

3. **🧠 Social Listening & Sentiment Tracking**
   - Scrape LinkedIn posts by keyword (e.g., “AI tools”, “remote work”, “layoffs”) to analyze community discussions and sentiment around specific topics.

4. **📈 Competitive Intelligence**
   - Monitor competitor company pages and posts for new job openings or strategic announcements.
   - Track which technologies or job roles competitors are hiring for.

5. **📚 Academic or Data Science Research**
   - Use the dataset for research projects in **labor economics**, **recruitment analytics**, or **social media content analysis**.
   - Ideal for Kaggle-style projects analyzing hiring patterns, job descriptions, and post engagement metrics.

6. **🧰 Automation Template for Other Platforms**
   - Use this structure as a base to build stealth scrapers for other sites (e.g., Indeed, Glassdoor, or Twitter) — the modular design makes adaptation easy.

---

> 💡 **In short:**  
> This scraper isn’t just a tool — it’s a foundation for scalable, stealthy, and structured web automation across data science, recruiting, and business analytics domains.

## 🧾 License

MIT License — free for personal and commercial use.
Attribution appreciated 💙
