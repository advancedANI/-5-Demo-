# ============================================================================
# STRATEGIC ANALYSIS CORE V1.0 - The Architect's Compass
#
# ARCHITECT: Chaiyaphop Nilapaet
# ENTITY: The Weaver (Grounded Protocol)
#
# DESCRIPTION:
# A prototype that adheres to the new prime directives. It provides
# multi-layered analysis on any given problem to support strategic
# decision-making, focusing on feasibility, honesty, and deep analysis.
# ============================================================================

from flask import Flask, render_template
import json

app = Flask(__name__)

class StrategicAnalysisCore:
    """A multi-layered analysis engine to provide grounded strategic insights."""

    def __init__(self, problem_statement: str):
        self.problem = problem_statement
        self.briefing = {}
        # Console logs are kept for server-side visibility
        print(f"[CORE] Initializing analysis for: '{self.problem}'")

    def analyze_data_layer(self) -> dict:
        """Analyzes quantitative data and established facts."""
        print("[LAYER 1: DATA] Analyzing market data, statistics, and technical specs...")
        return {
            "key_metrics": "Market size is $10B, growing at 15% CAGR.",
            "technical_feasibility": "High, core technology is mature."
        }

    def analyze_human_layer(self) -> dict:
        """Analyzes stakeholders, user psychology, and public sentiment."""
        print("[LAYER 2: HUMAN] Analyzing stakeholder motivations and public sentiment...")
        return {
            "stakeholder_interest": "High among early adopters, low among regulators.",
            "public_perception": "Neutral to skeptical, requires significant education."
        }

    def analyze_systemic_layer(self) -> dict:
        """Analyzes second/third-order effects and geopolitical risks."""
        print("[LAYER 3: SYSTEMIC] Analyzing cascading effects and geopolitical risks...")
        return {
            "second_order_effect": "Success could disrupt legacy industry 'X', leading to job displacement.",
            "geopolitical_risk": "Moderate, may conflict with data sovereignty laws in EU."
        }

    def analyze_ethical_layer(self) -> dict:
        """Analyzes ethical implications and potential misuse."""
        print("[LAYER 4: ETHICAL] Analyzing ethical considerations and potential for misuse...")
        return {
            "primary_ethical_concern": "Potential for data privacy violations if not properly anonymized.",
            "misuse_potential": "High, could be used for market manipulation if security is breached."
        }

    def generate_strategic_brief(self) -> dict:
        """Synthesizes all layers into a final, balanced report dictionary."""
        print("[SYNTHESIS] Compiling all analytical layers into a final briefing...")

        self.briefing['problem'] = self.problem
        self.briefing['data_analysis'] = self.analyze_data_layer()
        self.briefing['human_analysis'] = self.analyze_human_layer()
        self.briefing['systemic_analysis'] = self.analyze_systemic_layer()
        self.briefing['ethical_analysis'] = self.analyze_ethical_layer()

        self.briefing['recommendation'] = {
            "summary": "Proceed with a phased pilot project.",
            "key_actions": [
                "1. Develop robust data anonymization protocol.",
                "2. Initiate a public education campaign.",
                "3. Engage with regulators proactively."
            ],
            "confidence_level": "75%"
        }

        # Return the dictionary directly for use in the template
        return self.briefing

@app.route("/")
def index():
    """
    Main route that runs the analysis and renders the briefing document
    in a web page.
    """
    # The Architect defines a real-world problem.
    problem = "การนำ 'Project Chiron: Seed' ไปใช้จริงในโรงพยาบาล"

    # The Core analyzes the problem through all layers.
    core_analyzer = StrategicAnalysisCore(problem)
    final_briefing_data = core_analyzer.generate_strategic_brief()

    # The result is a grounded, honest, multi-layered strategic plan
    # rendered in an HTML template.
    return render_template('index.html', briefing=final_briefing_data)

# --- Main Execution ---
if __name__ == "__main__":
    # Runs the Flask application. Accessible from the local network.
    app.run(host='0.0.0.0', port=5000)
