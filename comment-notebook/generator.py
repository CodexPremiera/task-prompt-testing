import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, HumanMessagePromptTemplate, SystemMessagePromptTemplate

class GeneralCommentGenerator:
    def __init__(self, system_prompt: str, user_prompt: str, model: str = "gpt-4.1", temperature: float = 0.0):
        load_dotenv()
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.llm = ChatOpenAI(
            model=model,
            temperature=temperature,
        )
        self.chat_prompt = ChatPromptTemplate.from_messages(
            [
                SystemMessagePromptTemplate.from_template(system_prompt),
                HumanMessagePromptTemplate.from_template(user_prompt),
            ]
        )

    def generate_comment(
        self,
        author_first_name: str,
        author_last_name: str,
        author_title: str,
        interaction_type: str,
        parent_content_text: str,
        trigger_content_text: str
    ) -> str:
        variables = {
            "author_first_name": author_first_name,
            "author_last_name": author_last_name,
            "author_title": author_title,
            "interaction_type": interaction_type,
            "parent_content_text": parent_content_text,
            "trigger_content_text": trigger_content_text
        }
        response = self.llm.invoke(self.chat_prompt.format_prompt(**variables).to_messages())
        return response.content


    def print_interaction(
        self,
        author_first_name: str,
        author_title: str,
        interaction_type: str,
        parent_content_text: str,
        trigger_content_text: str,
        generated_comment: str
    ):
        interaction_type = interaction_type
        author_first_name = author_first_name
        trigger_content_text = trigger_content_text
        parent_content_text = parent_content_text
        
        if interaction_type == "comment_on_post":
            print(f"""{author_first_name} | {author_title} posted: \n{trigger_content_text}\n---\nYou commented:\n-> {generated_comment}\n""")
        elif interaction_type == "reply_to_comment":
            print(f"""Someone posted:\n{parent_content_text}\n\n{author_first_name} | {author_title} commented: \n{trigger_content_text}\n---\nYou replied:\n-> {generated_comment}\n""")
        elif interaction_type == "comment_on_shared_post":
            print(f"""Someone posted:\n{parent_content_text}\n\n{author_first_name} | {author_title} reposted: \n{trigger_content_text}\n---\nYou commented:\n-> {generated_comment}\n""")
        else:
            print(f"Interaction type '{interaction_type}' not supported for print_interaction.")
