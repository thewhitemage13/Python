"""Завдання 1
Створіть клас «Стаття», який має зберігати таку інформацію:
назва статті;
автор статті;
кількість знаків;
назву видання або сайту, де стаття була вперше опублікована;
короткий опис.
Створіть необхідні методи для цього класу. Реалізуйте MVC-патерн для класу «Стаття» та код для використання моделі, контролера та представлення.
"""

from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class Article:
    article_name: str
    author: str
    count_chars: int
    publisher_name: str
    desc: str

class Articles_Repository:

    def __init__(self):
        self.articles = [
            Article("Python 2000", "Bill Gate", 567, "Microsoft", "Very nice ariticles"),
            Article("C++ 2020", "Bill Gate", 234, "Ubisoft", "Very interesting ariticles")
        ]

    def add_article(self, article: Article) -> None:
        self.articles.append(article)
    
    def get_articles(self) -> List[Article]:
        return self.articles

class View:
    def input_article(self) -> Article:
        a_n = input("Input article name: ")
        a = input("Input author: ")
        ch = input("Input count chars: ")
        p = input("Input publisher: ")
        d = input("Input desc: ")
        return Article(a_n, a, int(ch), p, d)
    
    def show_article(self, articles: List[Article]) -> None:
        for article in articles:
            print(
                f"{article.article_name} {article.author} {article.count_chars} {article.publisher_name} {article.desc}"
            )
    
    def show_menu(self) -> int:
        print("*"*80)
        print("1 - Add article")
        print("2 - Show articles")
        print("3 - Exit")
        result = int(input("Choose what to do: \n"))
        print("*"*80)
        return result
    
class Controller:
    def __init__(self, model: Articles_Repository, view: View) -> None:
        self.model = model
        self.view = view

    def action_input_article(self) -> None:
        article = self.view.input_article()
        self.model.add_article(article)

    def action_show_articles(self) -> None:
        articles = self.model.get_articles()
        self.view.show_article(articles)


object_controller = Controller(Articles_Repository(), View())
while True:
    result = object_controller.view.show_menu()
    match result:
        case 1:
            object_controller.action_input_article()
        case 2:
            object_controller.action_show_articles()
        case 3:
            print("Goodbye")
            break
        case _:
            print("\nWrong Choice\n")