# Nonprofit Grant Writing Assistant

An AI-powered tool that helps nonprofit organizations generate compelling grant proposal narratives using the Claude API.

## What it does

Takes basic information about a nonprofit and generates a professional 3-paragraph grant narrative covering:
- The problem the program solves
- How the program works and who it serves  
- Why the funder should invest

## Why I built it

Small nonprofits often lack the staff or budget to hire professional grant writers, yet compelling narratives are critical to securing funding. This tool makes grant writing more accessible for under-resourced organizations.

## How to use it

1. Clone this repository
2. Install the Anthropic library: `pip3 install anthropic`
3. Set your API key: `export ANTHROPIC_API_KEY="your-key-here"`
4. Run: `python3 grant_helper.py`
5. Answer the prompts and get your grant narrative

## Tech used

- Python
- Anthropic Claude API (claude-sonnet-4-6)
