# Mini-Assignment 3: CrewAI Basics

## Business Problem

This project addresses a common strategic challenge for Hong Kong-based direct-to-consumer (DTC) brands: **how to successfully expand into the Southeast Asian e-commerce market**. With SEA's e-commerce market projected to exceed $200 billion by 2027, the region offers immense growth potential — but entering requires navigating diverse regulatory environments, fragmented logistics networks, and intense competition from both local and international players. This crew automates the strategic analysis pipeline that a consulting firm would typically charge hundreds of thousands of dollars to produce.

The script supports **custom topics via command-line arguments** (`python crew.py "Your topic"`), includes comprehensive **error handling** with actionable troubleshooting, and **auto-saves** the final report to a timestamped Markdown file.

## How to Run

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Configure API Key:**
   Create a `.env` file in the root directory (you can copy `.env.example` if available) and add your DeepSeek API key:
   ```env
   DEEPSEEK_API_KEY=sk-your_actual_api_key_here
   ```
   *Note: The script features built-in environment validation and will clearly prompt you if the key is missing or invalid.*
3. **Execute:**
   ```bash
   python crew.py
   # Or with a custom topic:
   # python crew.py "Your custom business analysis topic"
   ```

## How the 3 Agents Work Together

The crew follows a sequential, consulting-style workflow. **Agent 1 (Senior Market Research Analyst)** conducts comprehensive market research across the top 5 SEA markets, analyzing market sizes, platform landscapes, consumer behavior, and regulatory environments. This research output is then passed as context to **Agent 2 (Market Entry Strategy Analyst)**, who applies structured analytical frameworks — SWOT analysis, country prioritization matrices, and competitive positioning — to transform raw data into strategic recommendations. Finally, **Agent 3 (Executive Strategy Report Writer)** receives both the research and analysis, synthesizing everything into a polished, C-suite-ready strategy report with an executive summary, phased implementation roadmap, KPIs, and risk mitigation plans.

## Challenges and Solutions

1. **Agent backstory depth**: Initially, generic backstories produced generic outputs. By crafting rich, consulting-professional backstories (e.g., "former McKinsey engagement manager with 8 years in Asia"), the agents produced significantly more structured, professional-grade analyses.

2. **Context dependency design**: Deciding which tasks should receive context from which predecessors required careful thought. Making Task 3 depend on both Task 1 and Task 2 (rather than just Task 2) ensured the Writer had access to raw data for specific citations, not just the Analyst's interpretations.

3. **Output format consistency**: The agents sometimes produced outputs in inconsistent formats. Adding explicit expected output specifications with Markdown format requirements (e.g., "A comprehensive market research brief (in Markdown format) covering...") guided the agents toward structured, consistent deliverables.

4. **Error handling for usability**: The initial version would crash silently if the API key was missing. Adding environment validation with clear error messages (e.g., "Please edit the .env file and set your actual DeepSeek API key") and try-except blocks around crew execution with troubleshooting tips made the script usable by anyone.

## What I Would Change

With more time, I would add **custom tools** for the Researcher agent — specifically a web search tool and a market data API integration — to enable real-time data gathering rather than relying solely on the LLM's training data. This would make the market research more current and verifiable, bringing the analysis closer to what a human research team would produce.
