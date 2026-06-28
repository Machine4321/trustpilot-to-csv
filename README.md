# 🚀 Trustpilot Reviews to CSV & JSON (Python Scraper & API Alternative)

An easy-to-use, ultra-fast Python integration script to download customer reviews, ratings, and business replies from any company profile on **Trustpilot.com** and export them to **CSV** or **JSON**.

This script utilizes the high-performance **[Trustpilot Reviews Scraper Actor on Apify](https://apify.com/knobby_wallpaper/trustpilot-reviews-scraper)**. Because it reads the pre-rendered server data instead of driving a heavy headless browser, it runs in milliseconds and requires no proxy configuration on your end.

---

## ⚡ Features

*   **Export to Multiple Formats**: Easily download reviews as **CSV**, **JSON**, **Excel (XLSX)**, or **XML**.
*   **No Headless Browser Required**: Runs 100x faster than Selenium/Puppeteer scripts.
*   **Comprehensive Metadata**: Download review IDs, ratings, text, dates, helpful vote counts, reviewer country, reviewer verification status, and official business replies.
*   **Automatic Pagination**: Supports downloading thousands of reviews across multiple pages.

---

## 🛠️ Prerequisites

1.  **Python 3.8+** installed.
2.  An **Apify Account** (you can sign up for free at [apify.com](https://apify.com)).
3.  Your personal **Apify API Token** (available in your [Apify Account Settings](https://console.apify.com/account#/integrations)).

---

## 📥 Setup Instructions

1.  **Clone this repository**:
    ```bash
    git clone https://github.com/Machine4321/trustpilot-to-csv.git
    cd trustpilot-to-csv
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set your Apify API Token** as an environment variable:
    *   **Mac/Linux**:
        ```bash
        export APIFY_TOKEN="your_personal_apify_token_here"
        ```
    *   **Windows (PowerShell)**:
        ```powershell
        $env:APIFY_TOKEN="your_personal_apify_token_here"
        ```
    *   **Windows (CMD)**:
        ```cmd
        set APIFY_TOKEN="your_personal_apify_token_here"
        ```

---

## 🚀 Usage

Run the export script:
```bash
python export_reviews.py
```

### How to Customize the Target Company

Open `export_reviews.py` and modify the `run_input` dictionary:
```python
run_input = {
    "domain": "google.com",  # Enter the target domain name here
    "maxPages": 5,           # Number of pages to scrape (20 reviews per page)
    "minRating": 1           # Extract reviews with this rating or higher
}
```

---

## 🔗 Using the Apify Actor directly (No Code Option)

If you don't want to run Python code locally, you can use the web interface of the scraper directly in your browser:
👉 **[Open Trustpilot Reviews Scraper on Apify Store](https://apify.com/knobby_wallpaper/trustpilot-reviews-scraper)**

Enter the company domain name, click **Start**, and download your dataset immediately as a CSV or Excel spreadsheet!
