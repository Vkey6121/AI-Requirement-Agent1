from crewai_tools import FileReadTool

template_tool = FileReadTool(
    file_path="../knowledge/templates.txt"
)