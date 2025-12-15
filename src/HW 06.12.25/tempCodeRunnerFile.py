from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional
import sqlite3


# ----------------------------
# Data models
# ----------------------------
@dataclass
class Actor:
    full_name: str
    role: str


@dataclass
class Film:
    title: str
    genre: str
    director: str
    release_year: int
    duration_min: int
    studio: str
    actors: List[Actor]


# ----------------------------
# Model (Repository) - SQLite
# ----------------------------
class FilmsRepository:
    def __init__(self, db_path: str = "films.db") -> None:
        self.db_path = db_path
        self.__create_tables()

    def __connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def __create_tables(self) -> None:
        conn = self.__connect()
        cur = conn.cursor()

        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS films (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                genre TEXT NOT NULL,
                director TEXT NOT NULL,
                release_year INTEGER NOT NULL,
                duration_min INTEGER NOT NULL,
                studio TEXT NOT NULL
            );
            """
        )

        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS actors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                film_id INTEGER NOT NULL,
                full_name TEXT NOT NULL,
                role TEXT NOT NULL,
                FOREIGN KEY (film_id) REFERENCES films(id) ON DELETE CASCADE
            );
            """
        )

        conn.commit()
        conn.close()

    def add_film(self, film: Film) -> None:
        conn = self.__connect()
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO films (title, genre, director, release_year, duration_min, studio)
            VALUES (?, ?, ?, ?, ?, ?);
            """,
            (film.title, film.genre, film.director, film.release_year, film.duration_min, film.studio),
        )
        film_id = cur.lastrowid

        if film.actors:
            cur.executemany(
                """
                INSERT INTO actors (film_id, full_name, role)
                VALUES (?, ?, ?);
                """,
                [(film_id, a.full_name, a.role) for a in film.actors],
            )

        conn.commit()
        conn.close()

    def get_films(self) -> List[Film]:
        conn = self.__connect()
        cur = conn.cursor()

        cur.execute("SELECT id, title, genre, director, release_year, duration_min, studio FROM films ORDER BY id;")
        film_rows = cur.fetchall()

        films: List[Film] = []
        for (film_id, title, genre, director, release_year, duration_min, studio) in film_rows:
            cur.execute("SELECT full_name, role FROM actors WHERE film_id = ? ORDER BY id;", (film_id,))
            actor_rows = cur.fetchall()
            actors = [Actor(full_name=r[0], role=r[1]) for r in actor_rows]

            films.append(
                Film(
                    title=title,
                    genre=genre,
                    director=director,
                    release_year=int(release_year),
                    duration_min=int(duration_min),
                    studio=studio,
                    actors=actors,
                )
            )

        conn.close()
        return films

    def delete_all(self) -> None:
        """Опционально: быстро очистить БД (для тестов)."""
        conn = self.__connect()
        cur = conn.cursor()
        cur.execute("DELETE FROM actors;")
        cur.execute("DELETE FROM films;")
        conn.commit()
        conn.close()


# ----------------------------
# Template
# ----------------------------
class FilmTemplate(ABC):
    @abstractmethod
    def render(self, films: List[Film]) -> str:
        pass


class FilmTemplateTable(FilmTemplate):
    def render(self, films: List[Film]) -> str:
        if not films:
            return "No films in database.\n"

        line = "-" * 140
        result = "\n" + line + "\n"
        result += f"{'TITLE':20} | {'GENRE':12} | {'DIRECTOR':18} | {'YEAR':4} | {'DUR(min)':8} | {'STUDIO':15} | ACTORS\n"
        result += line + "\n"

        for film in films:
            actors_str = ", ".join([f"{a.full_name} ({a.role})" for a in film.actors]) if film.actors else "—"
            result += (
                f"{film.title[:20]:20} | {film.genre[:12]:12} | {film.director[:18]:18} | "
                f"{film.release_year:4} | {film.duration_min:8} | {film.studio[:15]:15} | {actors_str}\n"
            )

        result += line + "\n"
        return result


class FilmTemplateSimple(FilmTemplate):
    def render(self, films: List[Film]) -> str:
        if not films:
            return "No films in database.\n"

        result = ""
        for film in films:
            result += f"- {film.title} ({film.release_year}), {film.genre}, dir. {film.director}\n"
        return result


# ----------------------------
# View
# ----------------------------
class FilmsView:
    def __init__(self, model: FilmsRepository) -> None:
        self.model = model

    def render(self, template: FilmTemplate) -> str:
        films = self.model.get_films()
        return template.render(films)


# ----------------------------
# Console helpers (Controller-like part)
# ----------------------------
def input_int(prompt: str, min_value: Optional[int] = None, max_value: Optional[int] = None) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if min_value is not None and value < min_value:
                print(f"Value must be >= {min_value}")
                continue
            if max_value is not None and value > max_value:
                print(f"Value must be <= {max_value}")
                continue
            return value
        except ValueError:
            print("Please enter a valid integer.")


def input_film() -> Film:
    title = input("Film title: ").strip()
    genre = input("Genre: ").strip()
    director = input("Director: ").strip()
    release_year = input_int("Release year: ", min_value=1888, max_value=3000)
    duration_min = input_int("Duration (minutes): ", min_value=1, max_value=10000)
    studio = input("Studio: ").strip()

    actors: List[Actor] = []
    n = input_int("How many actors to add? ", min_value=0, max_value=100)

    for i in range(n):
        print(f"Actor #{i+1}:")
        full_name = input("  Full name: ").strip()
        role = input("  Role: ").strip()
        actors.append(Actor(full_name=full_name, role=role))

    return Film(
        title=title,
        genre=genre,
        director=director,
        release_year=release_year,
        duration_min=duration_min,
        studio=studio,
        actors=actors,
    )


def show_menu() -> int:
    print("\n" + "*" * 70)
    print("1 - Add film")
    print("2 - Show films (table)")
    print("3 - Show films (simple)")
    print("4 - Exit")
    print("*" * 70)
    return input_int("Choose: ", min_value=1, max_value=4)


def main() -> None:
    model = FilmsRepository("films.db")
    view = FilmsView(model)

    tpl_table = FilmTemplateTable()
    tpl_simple = FilmTemplateSimple()

    while True:
        choice = show_menu()

        if choice == 1:
            film = input_film()
            model.add_film(film)
            print("Film saved to SQLite.")
        elif choice == 2:
            print(view.render(tpl_table))
        elif choice == 3:
            print(view.render(tpl_simple))
        elif choice == 4:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()