from src.workflows.automation_workflow import AutomationWorkflow

class LangGraphWorkflow:

    def execute(self, task):
        workflow = AutomationWorkflow()
        return workflow.run(task)
