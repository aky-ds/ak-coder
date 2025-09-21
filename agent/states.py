from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict

class File(BaseModel):
    path: str = Field(description='The file to be created or edited.')
    purpose: str = Field(description='The purpose of the file, i.e. main logic file, data processing file etc.')

class Planner(BaseModel):
    name: str = Field(description='The name of the app')
    description: str = Field(description='The description of the app such as "An AI coder that does coding"')
    techstack: str = Field(description='The technology it uses such as HTML, JavaScript, and CSS')
    features: list[str] = Field(description="The features it uses such as 'user_authentication', 'data_upload'")
    files: List[File] = Field(description="A list of files to be created, each with a 'path' and 'purpose'")

class Implementation(BaseModel):
    filepath: str = Field(description='The path of the file which is created')
    task_description: str = Field(description='The description of the task that needs to be done on the file such as user_authentication or data preprocessing')

class TaskPlan(BaseModel):
    implementation_steps: list[Implementation] = Field(description="A list of steps to be taken to implement the task")
    model_config = ConfigDict(extra="allow")

class CoderState(BaseModel):
    task_plan: TaskPlan = Field(description="The plan for the task to be implemented")
    current_step_idx: int = Field(0, description="The index of the current step in the implementation steps")
    current_file_content: Optional[str] = Field(None, description="The content of the file currently being edited or created")
