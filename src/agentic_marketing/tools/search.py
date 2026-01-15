from duckduckgo_search import DDGS

from langchain.tools import tool
from langchain_community.document_loaders import WebBaseLoader

class SearchTools:
  
  @tool('search internet')
  def search_internet(query: str) -> str:
    """
    Use this tool to search the internet for information. This tools returns 5 results from DuckDuckGo search engine.
    """
    return SearchTools.search(query)
  
  @tool('search instagram')
  def search_instagram(query: str) -> str:
    """
    Use this tool to search Instagram. This tools returns 5 results from Instagram pages.
    """
    return SearchTools.search(f"site:instagram.com {query}", limit=5)
    
  @tool('open page')
  def open_page(url: str) -> str:
    """
    Use this tool to open a webpage and get the content.
    """
    loader = WebBaseLoader(url)    
    return loader.load()
    

  def search(query, limit=5):
    """
    Search using DuckDuckGo - no API key required.
    """
    try:
      with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=limit))
    except Exception as e:
      return f"Error performing search: {e}"
    
    if not results:
      return f"No results found for '{query}'"
    
    string = []
    for result in results:
      try:
        string.append(f"{result.get('title', '')}\n{result.get('body', '')}\n{result.get('href', '')}\n\n")
      except KeyError:
        continue
      
    return f"Search results for '{query}':\n\n" + "\n".join(string)
  
  
if __name__ == "__main__":
  print(SearchTools.search("test query"))