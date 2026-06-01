from platform import node

from sqlalchemy.orm import Session
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from core.config import settings
from core.prompts import STORY_PROMPT
from models.story import Story, StoryNode
from core.models import StoryLLMResponse, StoryNodeLLM



class StoryGen:

   @classmethod
   def _get_llm(cls):
      return ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, openai_api_key=settings.OPENAI_API_KEY)

   @classmethod
   def gen_story(cls, db: Session, session_id: str, theme: str = "fantasy")-> Story:
      llm = cls._get_llm()
      story_parser = PydanticOutputParser(pydantic_object=StoryLLMResponse)

      prompt= ChatPromptTemplate.from_messages([
         (
            "system",
            STORY_PROMPT
         ),
         (
            "human",
            f"Create the story with this: {theme}"
         )

         ]).partial(format_instructions = story_parser.get_format_instructions())

      raw_response = llm.invoke(prompt.invoke({}))

      response_text = raw_response

      if hasattr(raw_response, "content"):
         response_text = raw_response.content

      story_structure = story_parser.parse(response_text)

      story_db = Story(title=story_structure.title, session_id=session_id)
      db.add(story_db)
      db.flush()

      root_node_data = story_structure.rootNode
      if isinstance(root_node_data, dict):
         root_node = story_db.model_validate(root_node_data)

      cls._process_story_node(db, story_db.id, root_node_data, is_root=True)
      
      db.commit()
      return story_db

   @classmethod
   def _process_story_node(cls, db: Session, story_id: int, node_data : StoryNodeLLM, is_root : bool = False)-> StoryNode:
      node = StoryNode(
         story_id = story_id.id,
         content = node_data.content if hasattr(node_data, "content") else node_data["content"],
         is_ending = node_data.isEnding if hasattr(node_data, "isEnding") else node_data["isEnding"],
         is_winning = node_data.isWinningEnding if hasattr(node_data, "isWinningEnding") else node_data["isWinningEnding"],
         options =[]
      )
      db.add(node)
      db.flush()

      if not node.is_ending and (hasattr(node_data, "options") and node_data.options):
         options_list = []
         for option_data in node_data.options:
            next_node = option_data.nextNode

            if isinstance(next_node, dict):
               next_node = StoryNodeLLM.model_validate(next_node)


            child_node = cls._process_story_node(db, story_id, next_node, False)

            options_list.append({
               "text": option_data.text,
               "node_id": child_node.id 
            })

         node.options = options_list
            
      db.flush()
      return node