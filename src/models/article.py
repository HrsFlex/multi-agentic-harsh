from dataclasses import dataclass
from datetime import datetime
from typing import Optional 




@dataclass
class Article:
    title: str
    url: str
    published_at: datetime
    source: str
    summary: str = ""
    score: int = 0

    def __post_init__(self):
        #validating the initialization
        if not self.title:
            raise ValueError("Article must have a title")
        if not self.url:
            raise ValueError("Article must have a url")
        
    def to_markdown(self) -> str:
        #convert article to markdown format
        return f"""##{self.title}

**Source:** {self.source}
**URL:** {self.url}
**Published:** {self.published_at.strftime('%Y-%m-%d %H:%M')}  
**Score:** {self.score}


{self.summary}
"""

#Quick test
if __name__ == "__main__":
    article = Article(
        title="Test Article",
        url="https://example.com/test-article",
        published_at=datetime.now(),
        source="Example Source",
    )
    print(article.to_markdown())
    print("Article model worked! ")

