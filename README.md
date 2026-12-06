# dealayoscraper

A Scrapy project scaffold for collecting deal-related data. The project is
currently a starter template and does not include any spiders yet.

## Setup

1. Create and activate a virtual environment.
2. Install Scrapy:

   ```powershell
   python -m pip install Scrapy
   ```

3. Optionally create a local environment file from the example:

   ```powershell
   Copy-Item .env.example .env
   ```

   `.env` is ignored by Git. The project does not currently read environment
   variables; add project-specific values there as needed.

## Working with the project

Create a spider:

```powershell
scrapy genspider example example.com
```

List available spiders and run one:

```powershell
scrapy list
scrapy crawl example
```

Scrapy is configured to obey `robots.txt` and to limit requests per domain.
Review the target site's terms and crawling policies before running a spider.
