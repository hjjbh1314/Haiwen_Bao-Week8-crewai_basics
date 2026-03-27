"""
Mini-Assignment 3: CrewAI Basics
================================
A CrewAI crew with 3 agents collaborating on a business analysis task:
"How should a Hong Kong-based DTC consumer brand expand into the
Southeast Asian e-commerce market?"

Agents: Market Researcher → Strategic Analyst → Strategy Writer
Process: Sequential (each task builds on the previous one)

Usage:
    python crew.py                          # Run with default topic
    python crew.py "Your custom topic"      # Run with a custom topic
    python crew.py --help                   # Show usage information
"""

import os
import sys
import datetime
from dotenv import load_dotenv

# ── Environment Validation ───────────────────────────────────────────

def validate_environment():
    """Validate that all required environment variables are properly set."""
    load_dotenv()

    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key or api_key == "your_deepseek_api_key_here":
        print("ERROR: DEEPSEEK_API_KEY is not set or still contains the placeholder.")
        print("Please edit the .env file and set your actual DeepSeek API key:")
        print('  DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx')
        sys.exit(1)

    model = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
    base_url = os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com")

    print(f"  Model:    {model}")
    print(f"  API Base: {base_url}")
    print(f"  API Key:  {api_key[:8]}...{api_key[-4:]}")
    return api_key, model, base_url


def parse_topic():
    """Parse the analysis topic from command-line arguments or use default."""
    default_topic = (
        "How should a Hong Kong-based DTC consumer brand "
        "expand into the Southeast Asian e-commerce market?"
    )

    if len(sys.argv) > 1:
        if sys.argv[1] in ("--help", "-h"):
            print(__doc__)
            sys.exit(0)
        topic = " ".join(sys.argv[1:])
        print(f"  Custom topic: {topic}")
    else:
        topic = default_topic
        print(f"  Default topic: {topic}")
    return topic


# ── Agent & Task Factory ─────────────────────────────────────────────

def build_agents(llm):
    """Create the 3 agents with distinct roles, goals, and backstories."""
    researcher = Agent(
        role="Senior Market Research Analyst",
        goal=(
            "Conduct comprehensive research on the Southeast Asian e-commerce "
            "market, identifying key trends, major players, consumer behavior "
            "patterns, and regulatory considerations for a Hong Kong-based "
            "DTC brand entering the region."
        ),
        backstory=(
            "You are a seasoned market research analyst with 15+ years of "
            "experience in Asia-Pacific consumer markets. You previously led "
            "the APAC research division at Euromonitor International, where "
            "you published landmark reports on e-commerce adoption in emerging "
            "Southeast Asian economies. You have deep expertise in cross-border "
            "commerce, digital consumer behavior, and regulatory landscapes "
            "across ASEAN nations. Your research is known for being data-driven, "
            "nuanced, and actionable."
        ),
        llm=llm,
        verbose=True,
    )

    analyst = Agent(
        role="Market Entry Strategy Analyst",
        goal=(
            "Analyze the market research data using structured frameworks "
            "(MECE, SWOT, Porter's Five Forces) to identify the optimal market "
            "entry strategy, target country, channel mix, and positioning for "
            "a Hong Kong-based DTC brand in Southeast Asia."
        ),
        backstory=(
            "You are a former McKinsey engagement manager who spent 8 years "
            "advising Fortune 500 consumer goods companies on market entry "
            "strategies across Asia. You specialize in MECE decomposition and "
            "hypothesis-driven analysis. You led the Southeast Asia practice "
            "and have helped over 20 brands successfully enter markets like "
            "Thailand, Vietnam, Indonesia, and the Philippines. You are rigorous "
            "about separating signal from noise and always ground your "
            "recommendations in quantitative evidence and competitive benchmarks."
        ),
        llm=llm,
        verbose=True,
    )

    writer = Agent(
        role="Executive Strategy Report Writer",
        goal=(
            "Synthesize the market research and strategic analysis into a "
            "polished, executive-ready strategy report with clear recommendations, "
            "an actionable implementation roadmap, and key success metrics for "
            "the Southeast Asian market expansion."
        ),
        backstory=(
            "You are a business strategist and communications expert with a "
            "decade of experience at BCG and Bain. You are known for transforming "
            "complex data analyses into compelling strategic narratives that "
            "drive C-suite decision-making. Your reports follow the pyramid "
            "principle — leading with the answer, supporting with evidence, and "
            "closing with actionable next steps. You have a talent for making "
            "intricate market dynamics accessible to diverse stakeholders, from "
            "board members to operational teams."
        ),
        llm=llm,
        verbose=True,
    )
    return researcher, analyst, writer


def build_tasks(researcher, analyst, writer):
    """Create 3 tasks with context dependencies (task2→task1, task3→task1+task2)."""
    task1 = Task(
        description=(
            "Research the Southeast Asian e-commerce market for a Hong Kong-based "
            "DTC consumer brand considering regional expansion. Cover the "
            "following areas:\n"
            "1. Market size and growth trends for the top 5 SEA e-commerce "
            "markets (Indonesia, Thailand, Vietnam, Philippines, Malaysia)\n"
            "2. Key e-commerce platforms and their market shares (Shopee, Lazada, "
            "TikTok Shop, Tokopedia, etc.)\n"
            "3. Consumer behavior patterns: purchasing preferences, payment "
            "methods, mobile commerce adoption\n"
            "4. Cross-border e-commerce regulations and logistics challenges\n"
            "5. Competitive landscape: successful DTC brands that have expanded "
            "into SEA and their strategies"
        ),
        expected_output=(
            "A comprehensive market research brief (in Markdown format) covering:\n"
            "- Market size data and growth projections for top 5 SEA markets\n"
            "- Platform landscape analysis with market share breakdown\n"
            "- Consumer behavior insights and trends\n"
            "- Regulatory and logistics overview\n"
            "- 3-5 case studies of successful market entries"
        ),
        agent=researcher,
    )

    task2 = Task(
        description=(
            "Based on the market research, perform a structured strategic "
            "analysis for the Hong Kong DTC brand's SEA expansion. Your "
            "analysis should include:\n"
            "1. SWOT analysis of entering the SEA e-commerce market\n"
            "2. Country prioritization matrix — rank the top 5 SEA markets by "
            "attractiveness and ease of entry\n"
            "3. Channel strategy recommendation — which platforms to prioritize "
            "and why\n"
            "4. Competitive positioning analysis — how to differentiate against "
            "local and international competitors\n"
            "5. Risk assessment — top 5 risks and mitigation strategies\n"
            "6. Financial viability indicators — estimated unit economics and "
            "breakeven timeline"
        ),
        expected_output=(
            "A structured strategic analysis report (in Markdown format) including:\n"
            "- SWOT analysis matrix\n"
            "- Country ranking with scoring criteria\n"
            "- Channel strategy with platform recommendations\n"
            "- Competitive positioning map\n"
            "- Risk register with mitigation plans\n"
            "- Preliminary financial projections"
        ),
        agent=analyst,
        context=[task1],  # Uses market research output
    )

    task3 = Task(
        description=(
            "Synthesize the market research and strategic analysis into a "
            "polished executive strategy report for the Hong Kong DTC brand's "
            "Southeast Asian expansion. The report should:\n"
            "1. Open with an executive summary (key recommendation + rationale)\n"
            "2. Present the market opportunity with supporting data\n"
            "3. Detail the recommended entry strategy (target market, channel, "
            "positioning)\n"
            "4. Include a phased implementation roadmap (6-18 months)\n"
            "5. Define key performance indicators (KPIs) and success metrics\n"
            "6. Close with risk considerations and contingency plans\n"
            "The tone should be professional, concise, and decision-oriented."
        ),
        expected_output=(
            "A complete executive strategy report (1000-1500 words, in Markdown "
            "format) with the following sections:\n"
            "- Executive Summary\n"
            "- Market Opportunity Overview\n"
            "- Recommended Entry Strategy\n"
            "- Implementation Roadmap (phased)\n"
            "- KPIs and Success Metrics\n"
            "- Risk Considerations\n"
            "The report should be ready for C-suite presentation."
        ),
        agent=writer,
        context=[task1, task2],  # Uses both research and analysis
    )
    return task1, task2, task3


# ── Main Execution ───────────────────────────────────────────────────

if __name__ == "__main__":
    from crewai import Agent, Task, Crew, Process, LLM

    print("=" * 60)
    print("  CrewAI Business Analysis")
    print("  SEA E-Commerce Market Entry Strategy")
    print("=" * 60)

    # Step 1: Validate environment
    print("\n[1/4] Validating environment...")
    api_key, model, base_url = validate_environment()

    # Step 2: Parse topic
    print("\n[2/4] Configuring analysis topic...")
    topic = parse_topic()

    # Step 3: Build crew
    print("\n[3/4] Assembling crew...")
    try:
        llm = LLM(model=model, base_url=base_url, api_key=api_key)
        researcher, analyst, writer = build_agents(llm)
        task1, task2, task3 = build_tasks(researcher, analyst, writer)

        import os
        os.environ["CREWAI_TRACING_ENABLED"] = "true"
        
        crew = Crew(
            agents=[researcher, analyst, writer],
            tasks=[task1, task2, task3],
            process=Process.sequential,
            verbose=True,
            tracing=True,
        )
        print("  Agents:  Researcher → Analyst → Writer")
        print("  Process: Sequential")
        print("  Tasks:   3 (with context dependencies)")
    except Exception as e:
        print(f"ERROR: Failed to assemble crew: {e}")
        sys.exit(1)

    # Step 4: Execute
    print("\n[4/4] Executing crew...\n")
    print("-" * 60)
    try:
        result = crew.kickoff(inputs={"topic": topic})
    except Exception as e:
        print(f"\nERROR: Crew execution failed: {e}")
        print("Possible causes:")
        print("  - Invalid API key → double-check DEEPSEEK_API_KEY in .env")
        print("  - Network issue  → check your internet connection")
        print("  - Rate limit     → wait a moment and retry")
        sys.exit(1)

    # ── Output ───────────────────────────────────────────────────────
    print("\n" + "=" * 60)
    print("  FINAL REPORT")
    print("=" * 60)
    print(result)

    # Auto-save the final report to a timestamped file
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"report_{timestamp}.md"
    try:
        with open(report_file, "w", encoding="utf-8") as f:
            f.write(f"# SEA E-Commerce Market Entry Strategy Report\n\n")
            f.write(f"**Generated:** {datetime.datetime.now().isoformat()}\n")
            f.write(f"**Topic:** {topic}\n\n---\n\n")
            f.write(str(result))
        print(f"\n✅ Report saved to: {report_file}")
    except IOError as e:
        print(f"\n⚠️  Could not save report file: {e}")

    print("\nDone.")
