"""This module contains the story model used to represent the generated story"""
from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field


class StoryOptionLLM(BaseModel):
   """Represents a node in the story, which situation and options"""
   text : str = Field(description="The text of the option show to the user")
   nextNode : Dict[str, Any] = Field(description="The next node option and its content")

class StoryNodeLLM(BaseModel):
   """Represents a node in the story, which situation and options"""
   content : str = Field(description="The content of the story node")
   isEnding : bool = Field(description="Whether this node is an ending or not")
   isWinningEnding : bool = Field(description="Whether this node is a winning ending")
   options : Optional[List[StoryOptionLLM]] = Field(default=None, description="The options available at this node, if any")

class StoryLLMResponse(BaseModel):
   """Represents the response from the LLM when generating a story"""
   title : str = Field(description="The title of the story")
   rootNode : StoryNodeLLM = Field(description="The root node of the story, which contains the initial situation")



