from src.agents.research_agent import ResearchAgent
from src.agents.analysis_agent import AnalysisAgent
from src.agents.execution_agent import ExecutionAgent

class AutomationWorkflow:

    def run(self, task):

        research = ResearchAgent().execute(task)

        analysis = AnalysisAgent().execute(research)

        execution = ExecutionAgent().execute(
            analysis["recommendation"]
        )

        return {
            "research": research,
            "analysis": analysis,
            "execution": execution
        }
