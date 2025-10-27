from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import Tool
from datetime import datetime

search = DuckDuckGoSearchRun()
seatch_tool = Tool(
    name="Search",
    func=search.run,
    description="Search the web for information, use this tool for gnereic queations",
)

api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=100) 
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper) #spezifische worte oder persönlichkeiten



def save_to_txt(data: str, filename: str = "research_output.txt"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text = f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)
    
    return f"Data successfully saved to {filename}"

save_tool = Tool(
    name="save_txt_to_file",
    func=save_to_txt,
    description="Save structured research data to a text file",
)


###Wie kann ich mein llm dazu bringen, dass es dieses Tool benutzen??? 
