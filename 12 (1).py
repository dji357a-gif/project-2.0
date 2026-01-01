"""
МУЗИЧНИЙ ФЕСТИВАЛЬ ТУР - ІГРОВА ВЕРСІЯ
З коментарями поясненнями структури ООП
"""

import time
import random
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import os


# ==================== СИСТЕМА КОЛЬОРІВ ====================

# [КЛАС] Допоміжний клас. Не створює об'єктів, використовується як набір констант.
class Colors:
    """Кольори для консолі"""
    # [ВЛАСТИВОСТІ КЛАСУ] Статичні змінні, доступні через Colors.RED
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'


# ==================== СИСТЕМА ДОСЯГНЕНЬ ====================

# [КЛАС] Відповідає за логіку нагород
class AchievementSystem:
    """Система досягнень та нагород"""

    # [КОНСТРУКТОР] Метод, що викликається при створенні об'єкта
    def __init__(self):
        # [ВЛАСТИВІСТЬ] Словник з даними про досягнення (стан об'єкта)
        self.achievements = {
            "first_city": {"name": "Перше місто", "description": "Відвідайте перше місто", "unlocked": False,
                           "reward": 100},
            "ticket_master": {"name": "Майстер квитків", "description": "Продайте 50 квитків", "unlocked": False,
                              "reward": 200},
            "food_tycoon": {"name": "Тир їжі", "description": "Продайте 100 одиниць їжі", "unlocked": False,
                            "reward": 150},
            "merch_king": {"name": "Король мерчу", "description": "Продайте 50 одиниць мерчу", "unlocked": False,
                           "reward": 180},
            "europe_tour": {"name": "Європейський тур", "description": "Відвідайте 5 європейських міст",
                            "unlocked": False, "reward": 300},
            "millionaire": {"name": "Мільйонер", "description": "Заробіть $10,000", "unlocked": False, "reward": 500},
            "perfect_festival": {"name": "Ідеальний фестиваль", "description": "Проведіть фестиваль без інцидентів",
                                 "unlocked": False, "reward": 400},
            "crowd_pleaser": {"name": "Улюбленець публіки", "description": "Задовольніть 100 відвідувачів",
                              "unlocked": False, "reward": 250}
        }
        self.unlocked_achievements = []
        self.total_reward_points = 0

    # [МЕТОД] Виконує дію: перевіряє умови
    def check_achievements(self, festival_state):
        """Перевіряє досягнення на основі стану фестивалю"""
        new_achievements = []

        # Логіка перевірки умов
        if festival_state["cities_visited"] >= 1 and not self.achievements["first_city"]["unlocked"]:
            # [ВИКЛИК МЕТОДУ] Один метод класу викликає інший метод того ж класу (self.method)
            self.unlock_achievement("first_city", new_achievements)

        if festival_state["tickets_sold"] >= 50 and not self.achievements["ticket_master"]["unlocked"]:
            self.unlock_achievement("ticket_master", new_achievements)

        if festival_state["food_sold"] >= 100 and not self.achievements["food_tycoon"]["unlocked"]:
            self.unlock_achievement("food_tycoon", new_achievements)

        if festival_state["merch_sold"] >= 50 and not self.achievements["merch_king"]["unlocked"]:
            self.unlock_achievement("merch_king", new_achievements)

        if festival_state["cities_visited"] >= 5 and not self.achievements["europe_tour"]["unlocked"]:
            self.unlock_achievement("europe_tour", new_achievements)

        if festival_state["total_balance"] >= 10000 and not self.achievements["millionaire"]["unlocked"]:
            self.unlock_achievement("millionaire", new_achievements)

        if festival_state["incidents"] == 0 and festival_state["cities_visited"] >= 3 and not \
        self.achievements["perfect_festival"]["unlocked"]:
            self.unlock_achievement("perfect_festival", new_achievements)

        return new_achievements

    # [МЕТОД] Змінює внутрішній стан об'єкта (робить досягнення розблокованим)
    def unlock_achievement(self, achievement_id, new_achievements):
        """Розблоковує досягнення"""
        achievement = self.achievements[achievement_id]
        achievement["unlocked"] = True
        self.unlocked_achievements.append(achievement)
        self.total_reward_points += achievement["reward"]
        new_achievements.append(achievement)

        print(f"\n{Colors.YELLOW}=== ДОСЯГНЕННЯ РОЗБЛОКОВАНО! ==={Colors.END}")
        print(f"{Colors.YELLOW}{achievement['name']}{Colors.END}")
        print(f"{Colors.CYAN}{achievement['description']}{Colors.END}")
        print(f"{Colors.GREEN}Нагорода: {achievement['reward']} RP{Colors.END}")

    def show_achievements(self):
        """Показує всі досягнення"""
        print(f"\n{Colors.CYAN}=== СИСТЕМА ДОСЯГНЕНЬ ==={Colors.END}")

        print(f"\n{Colors.GREEN}Розблоковані ({len(self.unlocked_achievements)}):{Colors.END}")
        for ach in self.unlocked_achievements:
            print(f"   {ach['name']} - {ach['description']} (+{ach['reward']} RP)")

        print(f"\n{Colors.YELLOW}Не розблоковані:{Colors.END}")
        for ach_id, ach in self.achievements.items():
            if not ach["unlocked"]:
                print(f"   {ach['name']} - {ach['description']}")

        print(f"\n{Colors.PURPLE}Загальні очки: {self.total_reward_points} RP{Colors.END}")


# ==================== СИСТЕМА ПРОКАЧКИ ====================

class UpgradeSystem:
    """Система покращення фестивалю"""

    def __init__(self):
        # [ВЛАСТИВІСТЬ] Словник всіх можливих покращень
        self.upgrades = {
            "sound_system": {
                "name": "Покращена звукова система",
                "description": "Збільшує задоволення відвідувачів на 10%",
                "cost": 500,
                "level": 0,
                "max_level": 3,
                "effect": "visitor_satisfaction"
            },
            "lighting": {
                "name": "Професійне освітлення",
                "description": "Збільшує продажі квитків на 15%",
                "cost": 800,
                "level": 0,
                "max_level": 2,
                "effect": "ticket_sales"
            },
            "food_quality": {
                "name": "Покращена якість їжі",
                "description": "Збільшує продажі їжі на 20%",
                "cost": 400,
                "level": 0,
                "max_level": 3,
                "effect": "food_sales"
            },
            "merch_design": {
                "name": "Кращий дизайн мерчу",
                "description": "Збільшує продажі мерчу на 25%",
                "cost": 600,
                "level": 0,
                "max_level": 2,
                "effect": "merch_sales"
            },
            "security": {
                "name": "Додаткова безпека",
                "description": "Зменшує ймовірність інцидентів на 30%",
                "cost": 700,
                "level": 0,
                "max_level": 2,
                "effect": "security"
            },
            "marketing": {
                "name": "Покращений маркетинг",
                "description": "Збільшує кількість відвідувачів на 25%",
                "cost": 900,
                "level": 0,
                "max_level": 2,
                "effect": "visitor_count"
            }
        }
        self.purchased_upgrades = []

    def show_upgrades(self, balance):
        """Показує доступні вдосконалення"""
        print(f"\n{Colors.BLUE}=== МАГАЗИН ВДОСКОНАЛЕНЬ ==={Colors.END}")
        print(f"{Colors.CYAN}Ваш баланс: ${balance:,.2f}{Colors.END}\n")

        available = []
        for upgrade_id, upgrade in self.upgrades.items():
            if upgrade["level"] < upgrade["max_level"]:
                available.append((upgrade_id, upgrade))

        if not available:
            print(f"{Colors.YELLOW}Всі вдосконалення максимального рівня!{Colors.END}")
            return

        for i, (upgrade_id, upgrade) in enumerate(available, 1):
            status = f"Рівень {upgrade['level']}/{upgrade['max_level']}"
            affordable = balance >= upgrade["cost"]
            color = Colors.GREEN if affordable else Colors.RED
            print(f"{i}. {upgrade['name']}")
            print(f"   {upgrade['description']}")
            print(f"   {color}Вартість: ${upgrade['cost']:,.2f} | {status}{Colors.END}")
            print()

        return available

    # [МЕТОД ВЗАЄМОДІЇ] Цей метод приймає об'єкт `festival` і змінює його (знімає гроші)
    def purchase_upgrade(self, upgrade_id, festival):
        """Купує вдосконалення"""
        upgrade = self.upgrades[upgrade_id]

        if upgrade["level"] >= upgrade["max_level"]:
            print(f"{Colors.RED}Це вдосконалення вже максимального рівня!{Colors.END}")
            return False

        # [ПОЛІМОРФІЗМ/ВЗАЄМОДІЯ] Використання методу іншого об'єкта
        if festival.total_balance() < upgrade["cost"]:
            print(f"{Colors.RED}Недостатньо коштів для покупки!{Colors.END}")
            return False

        # Списуємо кошти через метод об'єкта festival
        festival.add_operational_cost(upgrade["cost"], f"Покупка: {upgrade['name']}")

        # Підвищуємо рівень
        upgrade["level"] += 1
        self.purchased_upgrades.append(upgrade_id)

        print(f"\n{Colors.GREEN}=== ВДОСКОНАЛЕННЯ КУПЛЕНО! ==={Colors.END}")
        print(f"{Colors.GREEN}{upgrade['name']}{Colors.END}")
        print(f"{Colors.CYAN}Новий рівень: {upgrade['level']}/{upgrade['max_level']}{Colors.END}")

        return True

    def apply_upgrade_effects(self, base_value, effect_type):
        """Застосовує ефекти вдосконалень"""
        multiplier = 1.0

        for upgrade_id, upgrade in self.upgrades.items():
            if upgrade["effect"] == effect_type and upgrade["level"] > 0:
                if effect_type == "visitor_satisfaction":
                    multiplier += 0.1 * upgrade["level"]
                elif effect_type == "ticket_sales":
                    multiplier += 0.15 * upgrade["level"]
                elif effect_type == "food_sales":
                    multiplier += 0.2 * upgrade["level"]
                elif effect_type == "merch_sales":
                    multiplier += 0.25 * upgrade["level"]
                elif effect_type == "security":
                    multiplier -= 0.15 * upgrade["level"]
                elif effect_type == "visitor_count":
                    multiplier += 0.25 * upgrade["level"]

        return int(base_value * multiplier)

    def get_upgrade_status(self):
        """Показує статус вдосконалень"""
        print(f"\n{Colors.PURPLE}=== СТАТУС ВДОСКОНАЛЕНЬ ==={Colors.END}")

        for upgrade_id, upgrade in self.upgrades.items():
            level_bar = "█" * upgrade["level"] + "░" * (upgrade["max_level"] - upgrade["level"])
            print(f"{upgrade['name']}: [{level_bar}] {upgrade['level']}/{upgrade['max_level']}")


# ==================== СИСТЕМА РІВНІВ ====================

class LevelSystem:
    """Система рівнів гравця"""

    def __init__(self):
        self.level = 1
        self.experience = 0
        self.experience_to_next_level = 100

    def add_experience(self, amount, reason=""):
        """Додає досвід"""
        self.experience += amount
        print(f"{Colors.CYAN}+{amount} досвіду за {reason}{Colors.END}")

        # Перевірка підвищення рівня
        while self.experience >= self.experience_to_next_level:
            self.level_up()

    def level_up(self):
        """Підвищує рівень"""
        self.experience -= self.experience_to_next_level
        self.level += 1
        self.experience_to_next_level = int(self.experience_to_next_level * 1.5)

        print(f"\n{Colors.YELLOW}=== ВИ ДОСТИГЛИ РІВНЯ {self.level}! ==={Colors.END}")
        print(f"{Colors.CYAN}Наступний рівень через {self.experience_to_next_level} досвіду{Colors.END}")

    def show_level_info(self):
        """Показує інформацію про рівень"""
        progress = (self.experience / self.experience_to_next_level) * 100
        level_bar = "█" * int(progress / 5) + "░" * (20 - int(progress / 5))

        print(f"\n{Colors.BLUE}Рівень: {self.level}{Colors.END}")
        print(f"{Colors.CYAN}Досвід: {self.experience}/{self.experience_to_next_level}{Colors.END}")
        print(f"{Colors.GREEN}[{level_bar}] {progress:.1f}%{Colors.END}")


# ==================== СИСТЕМА МІСТ ====================

class City:
    """Клас міста"""

    # [КОНСТРУКТОР] Приймає параметри при створенні міста
    def __init__(self, name: str, country: str, population: int, wealth_level: float, music_preference: str):
        # [ВЛАСТИВОСТІ] Характеристики конкретного міста
        self.name = name
        self.country = country
        self.population = population
        self.wealth_level = wealth_level
        self.music_preference = music_preference  # pop, rock, rap, electronic
        self.visited = False
        self.festival_rating = 0  # 0-5 зірочок

    # [МЕТОД] Створює список об'єктів класу Visitor
    def generate_visitors(self, count: int, upgrade_system):
        """Генерує відвідувачів з урахуванням вдосконалень"""
        base_count = count
        count = upgrade_system.apply_upgrade_effects(base_count, "visitor_count")

        visitors = []
        base_names = [
            ("Олександр", "Петров"), ("Анна", "Коваленко"), ("Максим", "Шевченко"),
            ("Ольга", "Бондар"), ("Іван", "Мельник"), ("Софія", "Кравченко"),
            ("Дмитро", "Ткаченko"), ("Катерина", "Коваль"), ("Артем", "Лисенко"),
            ("Наталія", "Савченко"), ("Андрій", "Пономаренко"), ("Марія", "Романенко")
        ]

        for i in range(count):
            first_name, last_name = random.choice(base_names)
            age = random.randint(18, 65)

            # Бюджет залежить від багатства міста та віку
            base_wallet = random.randint(30, 100) + (age - 18) // 2
            wallet_balance = base_wallet * self.wealth_level

            # [СТВОРЕННЯ ОБ'ЄКТА] Створюється екземпляр класу Visitor
            visitor = Visitor(first_name, last_name, age, wallet_balance)
            visitor.music_preference = self.music_preference
            visitors.append(visitor)

        print(f"{Colors.GREEN}Згенеровано {count} відвідувачів{Colors.END}")
        return visitors

    def get_city_info(self):
        """Отримує інформацію про місто"""
        wealth_desc = "багате" if self.wealth_level > 1.3 else "середнє" if self.wealth_level > 0.8 else "економ"
        rating_stars = "★" * int(self.festival_rating) + "☆" * (5 - int(self.festival_rating))

        return (f"{self.name}, {self.country} | "
                f"Населення: {self.population:,} | "
                f"Рівень: {wealth_desc} | "
                f"Музика: {self.music_preference} | "
                f"Рейтинг: {rating_stars}")

    def rate_festival(self, satisfaction_score):
        """Оцінює фестиваль"""
        new_rating = max(1, min(5, satisfaction_score // 20))
        if new_rating > self.festival_rating:
            self.festival_rating = new_rating
            print(f"{Colors.YELLOW}Місто {self.name} оцінило ваш фестиваль на {new_rating}/5 зірок!{Colors.END}")


# [СПИСОК ОБ'ЄКТІВ] Тут створюються екземпляри класу City і зберігаються в списку
CITIES = [
    City("Київ", "Україна", 2800000, 1.4, "pop"),
    City("Львів", "Україна", 720000, 1.2, "rock"),
    City("Одеса", "Україна", 1000000, 1.1, "rap"),
    City("Харків", "Україна", 1400000, 1.0, "electronic"),
    City("Дніпро", "Україна", 980000, 0.9, "pop"),
    City("Варшава", "Польща", 1800000, 1.6, "rock"),
    City("Краків", "Польща", 780000, 1.3, "pop"),
    City("Берлін", "Німеччина", 3700000, 1.8, "electronic"),
    City("Прага", "Чехія", 1300000, 1.5, "rock"),
    City("Будапешт", "Угорщина", 1700000, 1.2, "pop")
]


# ==================== СИСТЕМА ЧАСУ ====================

class FestivalTime:
    """Система часу фестивалю"""

    def __init__(self, start_date: datetime, duration_days: int = 30):
        self.start_date = start_date
        self.current_date = start_date
        self.duration_days = duration_days
        self.current_day = 1
        self.hour = 10
        self.minute = 0
        self.time_speed = 30
        self.season = self.get_season()

    def get_season(self):
        """Отримує пору року"""
        month = self.current_date.month
        if 3 <= month <= 5:
            return "Весна"
        elif 6 <= month <= 8:
            return "Літо"
        elif 9 <= month <= 11:
            return "Осінь"
        else:
            return "Зима"

    def advance_time(self, minutes: int = None):
        """Просуває час"""
        if minutes is None:
            minutes = self.time_speed

        old_day = self.current_day
        self.minute += minutes

        while self.minute >= 60:
            self.minute -= 60
            self.hour += 1

        while self.hour >= 24:
            self.hour -= 24
            self.current_day += 1
            self.current_date += timedelta(days=1)
            self.season = self.get_season()

        return self.current_day > old_day  # Повертає True якщо настав новий день

    def get_current_time(self):
        """Отримує поточний час"""
        return f"День {self.current_day}, {self.hour:02d}:{self.minute:02d}"

    def get_festival_progress(self):
        """Отримує прогрес фестивалю"""
        return f"Прогрес: {self.current_day}/{self.duration_days} днів"

    def is_festival_over(self):
        """Перевіряє чи закінчився фестиваль"""
        return self.current_day > self.duration_days

    def get_time_of_day(self):
        """Отримує час доби"""
        if 5 <= self.hour < 10:
            return "Ранок"
        elif 10 <= self.hour < 12:
            return "Передобід"
        elif 12 <= self.hour < 14:
            return "Обід"
        elif 14 <= self.hour < 17:
            return "Післяобід"
        elif 17 <= self.hour < 21:
            return "Вечір"
        elif 21 <= self.hour < 24:
            return "Ніч"
        else:
            return "Глибока ніч"


# ==================== СИСТЕМА ВІДСТЕЖЕННЯ ====================

class ChoiceTracker:
    """Відстеження виборів та наслідків"""

    def __init__(self):
        self.choices = []
        self.consequences = []
        self.festival_state = {
            "tickets_sold": 0,
            "revenue": 0.0,
            "losses": 0.0,
            "food_sold": 0,
            "merch_sold": 0,
            "performances_done": 0,
            "incidents": 0,
            "visitors_happy": 0,
            "visitors_sad": 0,
            "total_balance": 0.0,
            "cities_visited": 0,
            "total_visitors": 0,
            "artist_popularity": 0,
            "festival_rating": 0
        }
        self.score = 0

    def add_choice(self, menu: str, choice: str, description: str):
        """Додає вибір до історії"""
        choice_record = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "menu": menu,
            "choice": choice,
            "description": description
        }
        self.choices.append(choice_record)
        print(f"{Colors.CYAN}Зафіксовано вибір: {description}{Colors.END}")

    def add_consequence(self, choice_description: str, consequence: str, impact: str, score_change=0):
        """Додає наслідок вибору"""
        consequence_record = {
            "choice": choice_description,
            "consequence": consequence,
            "impact": impact,
            "time": datetime.now().strftime("%H:%M:%S"),
            "score_change": score_change
        }
        self.consequences.append(consequence_record)
        self.score += score_change

        color = Colors.GREEN if score_change > 0 else Colors.RED if score_change < 0 else Colors.YELLOW
        print(f"{color}Наслідок: {consequence} ({impact}) [{score_change:+d} очок]{Colors.END}")

    def update_state(self, key: str, value):
        """Оновлює стан фестивалю"""
        self.festival_state[key] = value

    def calculate_festival_rating(self):
        """Розраховує загальний рейтинг фестивалю"""
        rating = 5.0

        # Штрафи за проблеми
        if self.festival_state["incidents"] > 0:
            rating -= min(2.0, self.festival_state["incidents"] * 0.5)

        if self.festival_state["visitors_sad"] > self.festival_state["visitors_happy"]:
            rating -= 1.0

        if self.festival_state["total_balance"] < 0:
            rating -= 1.0

        # Бонуси за успіхи
        if self.festival_state["tickets_sold"] > 100:
            rating += 0.5
        if self.festival_state["cities_visited"] > 5:
            rating += 0.5

        return max(1.0, min(5.0, rating))

    def show_choice_history(self):
        """Показує історію виборів"""
        if not self.choices:
            print(f"\n{Colors.YELLOW}Історія виборів порожня{Colors.END}")
            return

        print(f"\n{Colors.CYAN}=== ІСТОРІЯ ВАШИХ ВИБОРІВ ==={Colors.END}")
        for i, choice in enumerate(self.choices, 1):
            print(f"{i}. [{choice['time']}] {choice['menu']} → {choice['description']}")

    def show_consequences(self):
        """Показує наслідки виборів"""
        if not self.consequences:
            print(f"\n{Colors.YELLOW}Наслідки ще не проявилися{Colors.END}")
            return

        print(f"\n{Colors.CYAN}=== НАСЛІДКИ ВАШИХ ВИБОРІВ ==={Colors.END}")
        for i, cons in enumerate(self.consequences, 1):
            score_color = Colors.GREEN if cons['score_change'] > 0 else Colors.RED if cons[
                                                                                          'score_change'] < 0 else Colors.YELLOW
            print(f"{i}. {cons['choice']}")
            print(f"   → {cons['consequence']} [{cons['impact']}]")
            print(f"   {score_color}[{cons['score_change']:+d} очок]{Colors.END}")

    def show_festival_state(self):
        """Показує поточний стан фестивалю"""
        festival_rating = self.calculate_festival_rating()
        rating_stars = "★" * int(festival_rating) + "☆" * (5 - int(festival_rating))

        print(f"\n{Colors.CYAN}=== ПОТОЧНИЙ СТАН ФЕСТИВАЛЮ ==={Colors.END}")
        print(f"Квитків продано: {self.festival_state['tickets_sold']}")
        print(f"Дохід: ${self.festival_state['revenue']:,.2f}")
        print(f"Витрати: ${self.festival_state['losses']:,.2f}")
        print(f"Баланс: ${self.festival_state['total_balance']:,.2f}")
        print(f"Їжі продано: {self.festival_state['food_sold']}")
        print(f"Мерчу продано: {self.festival_state['merch_sold']}")
        print(f"Виступів проведено: {self.festival_state['performances_done']}")
        print(f"Інцидентів: {self.festival_state['incidents']}")
        print(f"Міст відвідано: {self.festival_state['cities_visited']}")
        print(f"Всього відвідувачів: {self.festival_state['total_visitors']}")
        print(f"Задоволені відвідувачі: {self.festival_state['visitors_happy']}")
        print(f"Незадоволені відвідувачі: {self.festival_state['visitors_sad']}")
        print(f"Рейтинг фестивалю: {rating_stars} ({festival_rating:.1f}/5)")
        print(f"Очки гри: {self.score}")

        balance = self.festival_state['total_balance']

        if balance < -1000:
            financial_status = f"{Colors.RED}КАТАСТРОФІЧНІ ЗБИТКИ{Colors.END}"
            advice = f"{Colors.RED}Терміново змініть стратегію!{Colors.END}"
        elif balance < -500:
            financial_status = f"{Colors.RED}СЕРЙОЗНІ ЗБИТКИ{Colors.END}"
            advice = f"{Colors.RED}Продавайте більше квитків та мерчу!{Colors.END}"
        elif balance < 0:
            financial_status = f"{Colors.YELLOW}НЕВЕЛИКІ ЗБИТКИ{Colors.END}"
            advice = f"{Colors.YELLOW}Ще можна вийти в плюс!{Colors.END}"
        elif balance < 1000:
            financial_status = f"{Colors.GREEN}МАЙЖЕ В ПЛЮСІ{Colors.END}"
            advice = f"{Colors.GREEN}Непогано! Продовжуйте!{Colors.END}"
        elif balance < 5000:
            financial_status = f"{Colors.GREEN}В ПРИБУТКУ{Colors.END}"
            advice = f"{Colors.GREEN}Відмінно! Ви гарний організатор!{Colors.END}"
        else:
            financial_status = f"{Colors.BLUE}ВЕЛИКИЙ ПРИБУТОК{Colors.END}"
            advice = f"{Colors.BLUE}ФЕНОМЕНАЛЬНО! Ви майстер фестивалів!{Colors.END}"

        print(f"Фінансовий стан: {financial_status}")
        print(f"Порада: {advice}")


# Глобальні системи (Створення екземплярів класів для використання в усій грі)
tracker = ChoiceTracker()
achievement_system = AchievementSystem()
upgrade_system = UpgradeSystem()
level_system = LevelSystem()


# ==================== БАЗОВІ КЛАСИ ====================

# [БАЗОВИЙ КЛАС] Цей клас є основою для Artist та Visitor
class Person:
    """Базовий клас людини"""

    def __init__(self, first_name: str, last_name: str, age: int, email: str = "", phone: str = ""):
        # [ІНКАПСУЛЯЦІЯ] Змінні, що починаються з _, вважаються захищеними
        self._id = f"P-{abs(hash((first_name, last_name, datetime.now()))) % (10 ** 8)}"
        self._first_name = first_name
        self._last_name = last_name
        self._age = max(0, int(age))
        self._email = email
        self._phone = phone
        self._created = datetime.now()
        self._active = True

    # [ГЕТТЕР/GETTER] Метод, що дозволяє отримати доступ до захищеної змінної _id
    @property
    def id(self):
        return self._id

    # [ГЕТТЕР/GETTER] Метод, що створює віртуальну властивість (з'єднує ім'я та прізвище)
    @property
    def full_name(self):
        return f"{self._first_name} {self._last_name}"


class Item:
    """Клас предмета для продажу"""

    def __init__(self, name: str, price: float, stock: int = 10):
        self.name = name
        self.price = float(price)
        self.stock = int(stock)
        self.sold = 0

    # [МЕТОД] Перевіряє стан об'єкта
    def is_available(self):
        return self.stock > 0

    # [МЕТОД] Змінює стан об'єкта (зменшує кількість)
    def purchase(self, qty: int = 1):
        qty = max(1, int(qty))
        if self.stock >= qty:
            self.stock -= qty
            self.sold += qty
            return True
        return False


class PaymentSystem:
    """Система оплати"""

    def __init__(self):
        self.accounts: Dict[str, float] = {}
        self.transactions = []

    def register_account(self, account_id: str, initial: float = 0.0):
        self.accounts.setdefault(account_id, float(initial))
        return True

    def charge(self, account_id: str, amount: float) -> bool:
        amount = round(float(amount), 2)
        balance = self.accounts.get(account_id, 0.0)
        if balance + 1e-9 >= amount:
            self.accounts[account_id] = round(balance - amount, 2)
            self.transactions.append({"account": account_id, "amount": -amount})
            return True
        return False

    def refund(self, account_id: str, amount: float):
        amount = round(float(amount), 2)
        self.accounts[account_id] = round(self.accounts.get(account_id, 0.0) + amount, 2)
        self.transactions.append({"account": account_id, "amount": amount})
        return self.accounts[account_id]

    def balance(self, account_id: str):
        return round(self.accounts.get(account_id, 0.0), 2)


class Song:
    """Клас пісні"""

    def __init__(self, title: str, duration_sec: int, genre: str = "Unknown"):
        self.title = title
        self.duration_sec = max(1, int(duration_sec))
        self.genre = genre
        self.play_count = 0

    def play(self):
        self.play_count += 1
        return {"title": self.title, "play_count": self.play_count}


# [СПАДКУВАННЯ] Artist успадковує всі методи та властивості від класу Person
class Artist(Person):
    """Клас артиста"""

    def __init__(self, first_name, last_name, age, genre: str, fee: float):
        # [ВИКЛИК КОНСТРУКТОРА БАТЬКА] Ініціалізує ім'я, вік тощо з класу Person
        super().__init__(first_name, last_name, age)
        # Додаткові унікальні властивості артиста
        self.genre = genre
        self.fee = float(fee)
        self.songs: List = []
        self.popularity = 50
        self.energy = 100

    def add_song(self, song):
        if not any(s.title == song.title for s in self.songs):
            self.songs.append(song)
            return True
        return False

    def perform_song(self, song_title: str):
        for s in self.songs:
            if s.title == song_title:
                # [ВЗАЄМОДІЯ] Артист використовує метод пісні s.play()
                result = s.play()
                self.popularity = min(100, self.popularity + 1)
                self.energy = max(0, self.energy - 10)
                return result
        return None

    def get_setlist(self):
        return [s.title for s in self.songs]

    def rest(self):
        self.energy = min(100, self.energy + 30)
        return self.energy


class Ticket:
    """Клас квитка"""

    def __init__(self, ticket_type: str, price: float):
        self.id = f"T-{abs(hash((ticket_type, price, datetime.now()))) % (10 ** 8)}"
        self.ticket_type = ticket_type
        self.price = float(price)
        self.owner_id = None

    def purchase(self, buyer_id: str):
        self.owner_id = buyer_id
        return True


# [СПАДКУВАННЯ] Visitor також є Person
class Visitor(Person):
    """Клас відвідувача"""

    def __init__(self, first_name, last_name, age, wallet_balance: float = 0.0):
        # Виклик батьківського конструктора Person
        super().__init__(first_name, last_name, age)
        # Унікальні властивості відвідувача
        self.wallet_balance = float(wallet_balance)
        self.tickets = []
        self.purchases = []
        self.satisfaction = 100
        self.music_preference = "pop"
        self.energy = 100

    # [ВЗАЄМОДІЯ] Відвідувач взаємодіє з Фестивалем (festival)
    def buy_ticket(self, festival, ttype="General"):
        # Виклик методу іншого об'єкта (festival.sell_ticket)
        ticket = festival.sell_ticket(self, ttype)
        if ticket:
            self.purchases.append({"type": "ticket", "id": ticket.id, "price": ticket.price})
            self.satisfaction += 10
            level_system.add_experience(5, "продаж квитка")
            return True
        else:
            self.satisfaction -= 5
        return False

    def buy_food(self, vendor, item_name: str, festival):
        item = vendor.get_item(item_name)
        if not item or not item.is_available():
            self.satisfaction -= 3
            return False

        if festival.payment.charge(self.id, item.price):
            if item.purchase(1):
                sale = item.price
                vendor.daily_income += sale
                vendor.transactions.append({"item": item_name, "qty": 1, "sale": sale})
                tracker.update_state("food_sold", tracker.festival_state["food_sold"] + 1)
                self.purchases.append({"type": "food", "item": item_name, "price": sale})
                self.satisfaction += 5
                self.energy = min(100, self.energy + 20)
                level_system.add_experience(2, "продаж їжі")
                return True
            else:
                festival.payment.refund(self.id, item.price)

        self.satisfaction -= 2
        return False

    def enjoy_performance(self, artist):
        """Насолоджується виступом"""
        # Логіка зміни настрою залежно від артиста
        genre_match = 1 if artist.genre == self.music_preference else 0.5
        satisfaction_gain = int(10 * genre_match * (artist.popularity / 100))
        self.satisfaction = min(100, self.satisfaction + satisfaction_gain)
        self.energy = max(0, self.energy - 15)

        if genre_match == 1:
            # Використання @property full_name
            print(f"{Colors.GREEN}{self.full_name} обожнює {artist.genre} музику!{Colors.END}")

        return satisfaction_gain


class Stage:
    """Клас сцени"""

    def __init__(self, name: str, capacity: int = 1000):
        self.name = name
        self.capacity = int(capacity)
        self.performances = []

    def schedule_performance(self, performance):
        self.performances.append(performance)
        return True


class Performance:
    """Клас виступу"""

    def __init__(self, artist, stage, start_time: datetime, duration_min: int = 30):
        self.id = f"Perf-{abs(hash((artist.id, start_time))) % (10 ** 8)}"
        self.artist = artist
        self.stage = stage
        self.start_time = start_time
        self.started = False
        self.ended = False
        self.cancelled = False
        self.audience_enjoyment = 0

    def start(self):
        if self.cancelled:
            return False
        self.started = True
        return True

    def end(self):
        if not self.started:
            return False
        self.ended = True
        return True

    def cancel(self, reason: str = ""):
        self.cancelled = True
        return {"id": self.id, "reason": reason}


class Schedule:
    """Розклад виступів"""

    def __init__(self):
        self.performances: Dict[str, Performance] = {}

    def add(self, performance):
        self.performances[performance.id] = performance
        return True

    def get_upcoming(self):
        return [p for p in self.performances.values() if not p.cancelled]

    def cancel_performance(self, perf_id: str, reason: str = ""):
        p = self.performances.get(perf_id)
        if p:
            return p.cancel(reason)
        return None


class FoodVendor:
    """Постачальник їжі"""

    def __init__(self, name: str, location: str):
        self.name = name
        self.location = location
        self.menu: Dict[str, Item] = {}
        self.daily_income = 0.0
        self.transactions = []

    def add_item(self, item: Item):
        self.menu[item.name] = item
        return True

    def get_item(self, name: str) -> Optional[Item]:
        return self.menu.get(name)


class SouvenirShop:
    """Магазин мерчу"""

    def __init__(self, name: str):
        self.name = name
        self.inventory: Dict[str, Item] = {}
        self.sales = 0.0

    def add_merch(self, merch: Item):
        self.inventory[merch.name] = merch
        return True

    def sell(self, merch_name: str, qty: int = 1):
        m = self.inventory.get(merch_name)
        if m and m.purchase(qty):
            amount = round(m.price * qty, 2)
            self.sales += amount
            tracker.update_state("merch_sold", tracker.festival_state["merch_sold"] + qty)
            level_system.add_experience(3, "продаж мерчу")
            return amount
        return 0.0


class Weather:
    """Клас погоди"""

    def __init__(self):
        self.condition = "clear"
        self.precipitation_mm = 0.0
        self.temperature = 20

    def randomize(self):
        roll = random.random()
        if roll < 0.6:
            self.condition = "clear"
            self.temperature = random.randint(18, 28)
        elif roll < 0.85:
            self.condition = "rain"
            self.temperature = random.randint(10, 18)
        else:
            self.condition = "storm"
            self.temperature = random.randint(5, 15)
        return self.condition

    def is_bad(self):
        return self.condition in ("storm", "rain")

    def get_weather_info(self):
        return f"{self.condition.title()}, {self.temperature}°C"


class EmergencyService:
    """Служба безпеки"""

    def __init__(self):
        self.calls = []

    def check_incident(self, upgrade_system):
        base_chance = 0.15
        chance = base_chance * (1 - upgrade_system.apply_upgrade_effects(0, "security") / 100)

        if random.random() < chance:
            inc = {"id": f"INC-{len(self.calls) + 1}", "handled": False}
            self.calls.append(inc)
            tracker.update_state("incidents", tracker.festival_state["incidents"] + 1)
            return inc
        return None

    def dispatch(self, inc):
        if not inc:
            return False
        inc["handled"] = True
        return True


# [ГОЛОВНИЙ КЛАС] Об'єднує всі інші системи
class Festival:
    """Основний клас фестивалю"""

    def __init__(self, name: str, location: str, start_date, end_date):
        self.name = name
        self.location = location
        self.start_date = start_date
        self.end_date = end_date
        # [КОМПОЗИЦІЯ] Фестиваль "містить" в собі інші об'єкти (Stage, Artist, Visitor)
        self.stages: Dict[str, Stage] = {}
        self.artists: Dict[str, Artist] = {}
        self.visitors: Dict[str, Visitor] = {}
        self.vendors: Dict[str, FoodVendor] = {}
        self.shops: Dict[str, SouvenirShop] = {}
        self.payment = PaymentSystem()
        self.schedule = Schedule()
        # Приховані змінні (Інкапсуляція)
        self._budget = 0.0
        self._losses = 0.0
        self._ticket_types = {"General": 30.0, "VIP": 80.0}
        self.tickets_sold = []
        self.artist_fees = 0.0
        self.operational_costs = 0.0
        self.current_city = None

    def move_to_city(self, city: City):
        """Переїзд до нового міста"""
        self.current_city = city
        self.location = f"{city.name}, {city.country}"

        # Очищаємо старих відвідувачів
        self.visitors.clear()
        self.tickets_sold.clear()

        # Генеруємо нових відвідувачів
        base_visitor_count = min(20, city.population // 50000)
        # Виклик методу іншого класу (city.generate_visitors)
        new_visitors = city.generate_visitors(base_visitor_count, upgrade_system)

        for v in new_visitors:
            self.register_visitor(v)

        # Оновлюємо статистику
        tracker.update_state("cities_visited", tracker.festival_state["cities_visited"] + 1)
        tracker.update_state("total_visitors", tracker.festival_state["total_visitors"] + len(new_visitors))

        print(f"{Colors.GREEN}Фестиваль переїхав до {city.name}, {city.country}!{Colors.END}")
        print(f"{Colors.CYAN}Нові відвідувачі: {len(new_visitors)} осіб{Colors.END}")

        level_system.add_experience(50, "переїзд до нового міста")

        return new_visitors

    def add_stage(self, stage):
        self.stages[stage.name] = stage
        return True

    def register_artist(self, artist):
        self.artists[artist.id] = artist
        self.artist_fees += artist.fee
        self._losses += artist.fee
        tracker.update_state("losses", self._losses)
        return True

    def register_visitor(self, visitor):
        self.visitors[visitor.id] = visitor
        self.payment.register_account(visitor.id, visitor.wallet_balance)
        return True

    def open_ticket_sales(self, base_price: float = None, types: dict = None):
        if base_price is not None:
            self._ticket_types["General"] = float(base_price)
        if types:
            self._ticket_types.update(types)
        return self._ticket_types

    def sell_ticket(self, visitor, ttype: str = "General"):
        price = self._ticket_types.get(ttype, self._ticket_types["General"])
        ticket = Ticket(ttype, price)
        ok = self.payment.charge(visitor.id, price)
        if ok:
            ticket.purchase(visitor.id)
            visitor.tickets.append(ticket)
            self.tickets_sold.append(ticket)
            self._budget += price
            tracker.update_state("tickets_sold", len(self.tickets_sold))
            tracker.update_state("revenue", self.total_revenue())
            tracker.update_state("total_balance", self.total_balance())
            return ticket
        return None

    def add_operational_cost(self, amount: float, reason: str):
        self.operational_costs += amount
        self._losses += amount
        tracker.update_state("losses", self._losses)
        tracker.update_state("total_balance", self.total_balance())
        print(f"{Colors.RED}Додано витрати: {reason} - ${amount:,.2f}{Colors.END}")

    def add_sponsor_money(self, amount: float, sponsor_name: str):
        self._budget += amount
        tracker.update_state("revenue", self.total_revenue())
        tracker.update_state("total_balance", self.total_balance())
        print(f"{Colors.GREEN}{sponsor_name} проспонсорував: ${amount:,.2f}{Colors.END}")

    def total_revenue(self):
        ticket_income = sum(t.price for t in self.tickets_sold)
        vendor_income = sum(v.daily_income for v in self.vendors.values())
        shop_income = sum(s.sales for s in self.shops.values())
        return round(ticket_income + vendor_income + shop_income + self._budget, 2)

    def total_losses(self):
        return round(self._losses, 2)

    def total_balance(self):
        return round(self.total_revenue() - self.total_losses(), 2)

    def organize_concert(self, artist, visitors):
        """Організація концерту"""
        if artist.energy < 30:
            print(f"{Colors.RED}{artist.full_name} занадто втомлений для виступу!{Colors.END}")
            return False

        print(f"\n{Colors.YELLOW}КОНЦЕРТ {artist.full_name} ПОЧИНАЄТЬСЯ!{Colors.END}")

        total_enjoyment = 0
        for visitor in visitors[:10]:
            enjoyment = visitor.enjoy_performance(artist)
            total_enjoyment += enjoyment

        # Артисти виконують пісні
        for song in artist.songs[:2]:
            performance = artist.perform_song(song.title)
            if performance:
                print(
                    f"{Colors.CYAN}{artist.full_name} виконує '{song.title}' ({performance['play_count']} раз){Colors.END}")

        tracker.update_state("performances_done", tracker.festival_state["performances_done"] + 1)
        tracker.update_state("artist_popularity", artist.popularity)

        avg_enjoyment = total_enjoyment // len(visitors[:10])
        print(f"{Colors.GREEN}Середнє задоволення: {avg_enjoyment}/100{Colors.END}")

        level_system.add_experience(25, "організація концерту")
        tracker.add_consequence(f"Концерт {artist.full_name}",
                                f"Задоволення: {avg_enjoyment}/100",
                                "Успішний виступ", 15)

        return True


# ==================== ФУНКЦІЇ ІНТЕРАКТИВНОГО МЕНЮ ====================

def pause(sec=1):
    """Пауза у виконанні"""
    time.sleep(sec)


def clear_screen():
    """Очищення екрану"""
    os.system('cls' if os.name == 'nt' else 'clear')


def display_menu(title, options):
    """Відображення меню"""
    print(f"\n{Colors.CYAN}=== {title} ==={Colors.END}")
    for key, value in options.items():
        print(f" {key}. {value}")
    print(f"{Colors.CYAN}================{Colors.END}")


def get_user_choice(options):
    """Отримання вибору користувача"""
    while True:
        try:
            choice = input(f"\n{Colors.GREEN}Ваш вибір: {Colors.END}").strip().upper()
            if choice in options:
                return choice
            else:
                print(f"{Colors.RED}Неправильний вибір! Спробуйте ще раз.{Colors.END}")
        except KeyboardInterrupt:
            print(f"\n\n{Colors.YELLOW}До побачення!{Colors.END}")
            exit()


def setup_festival():
    """Налаштування початкового стану фестивалю"""
    print(f"{Colors.CYAN}Налаштування фестивалю...{Colors.END}")

    start_date = datetime.now()
    # [ІНІЦІАЛІЗАЦІЯ] Створення головного об'єкта гри
    fest = Festival("H-Town Fest Tour", "Україна", start_date, start_date + timedelta(days=30))

    # Початкові витрати
    fest.add_operational_cost(2000, "оренда майданчика")
    fest.add_operational_cost(1000, "обладнання та сцена")
    fest.add_operational_cost(500, "реклама та маркетинг")

    # Спонсорські кошти
    fest.add_sponsor_money(1500, "Local Business Association")

    # Створення сцени
    main_stage = Stage("Main Stage", capacity=500)
    fest.add_stage(main_stage)

    # [ІНІЦІАЛІЗАЦІЯ ОБ'ЄКТІВ] Створення артистів
    artist1 = Artist("Jerry", "Heil", 37, "pop", 2000.0)
    artist1.add_song(Song("Teresa & Maria", 240, "pop"))
    artist1.add_song(Song("Kupala", 210, "pop"))

    artist2 = Artist("Kalush", "Orchestra", 45, "rap", 1500.0)
    artist2.add_song(Song("Stefania", 300, "rap"))
    artist2.add_song(Song("Zori", 250, "rap"))

    artist3 = Artist("The", "Hardkiss", 40, "rock", 1800.0)
    artist3.add_song(Song("Жива", 280, "rock"))
    artist3.add_song(Song("Коханці", 260, "rock"))

    fest.register_artist(artist1)
    fest.register_artist(artist2)
    fest.register_artist(artist3)

    # Додавання їжі та мерчу
    vendor1 = FoodVendor("BurgerZone", "North")
    vendor1.add_item(Item("Burger", 5.0, stock=15))
    vendor1.add_item(Item("Juice", 2.0, stock=20))
    vendor1.add_item(Item("Pizza", 8.0, stock=10))
    fest.vendors[vendor1.name] = vendor1

    shop = SouvenirShop("MerchStand")
    shop.add_merch(Item("T-Shirt", 20.0, stock=12))
    shop.add_merch(Item("Cap", 12.0, stock=10))
    shop.add_merch(Item("Poster", 5.0, stock=20))
    fest.shops[shop.name] = shop

    # Початок з першого міста
    starting_city = CITIES[0]
    visitors = fest.move_to_city(starting_city)

    print(f"\n{Colors.GREEN}Початковий баланс фестивалю:{Colors.END}")
    print(f"   Витрати: ${fest.total_losses():,.2f}")
    print(f"   Доходи: ${fest.total_revenue():,.2f}")
    print(f"   Баланс: ${fest.total_balance():,.2f}")

    level_system.add_experience(100, "початок фестивалю")

    return fest, visitors, vendor1, shop


def cities_menu(fest, festival_time):
    """Меню вибору міста"""
    display_menu("ВИБІР НАСТУПНОГО МІСТА", {
        "1": "Українські міста",
        "2": "Європейські міста",
        "3": "Всі доступні міста",
        "4": "Випадкове місто",
        "5": "Рейтинги міст",
        "6": "Повернутися до головного меню"
    })

    choice = get_user_choice(["1", "2", "3", "4", "5", "6"])

    if choice == "1":
        ukrainian_cities = [city for city in CITIES if city.country == "Україна"]
        display_city_selection(ukrainian_cities, fest, festival_time, "Українські міста")
    elif choice == "2":
        european_cities = [city for city in CITIES if city.country != "Україна"]
        display_city_selection(european_cities, fest, festival_time, "Європейські міста")
    elif choice == "3":
        display_city_selection(CITIES, fest, festival_time, "Всі доступні міста")
    elif choice == "4":
        available_cities = [city for city in CITIES if not city.visited]
        if available_cities:
            selected_city = random.choice(available_cities)
            move_to_city_action(fest, selected_city, festival_time)
        else:
            print(f"{Colors.RED}Всі міста вже відвідані!{Colors.END}")
    elif choice == "5":
        show_city_ratings()

    pause(2)


def display_city_selection(cities, fest, festival_time, title):
    """Відображення вибору міста"""
    print(f"\n{Colors.CYAN}=== {title} ==={Colors.END}")

    available_cities = [city for city in cities if not city.visited]
    visited_cities = [city for city in cities if city.visited]

    if available_cities:
        print(f"\n{Colors.GREEN}Доступні міста:{Colors.END}")
        for i, city in enumerate(available_cities, 1):
            print(f"   {i}. {city.get_city_info()}")

        if visited_cities:
            print(f"\n{Colors.YELLOW}Відвідані міста:{Colors.END}")
            for city in visited_cities:
                print(f"   {city.get_city_info()}")

        print(f"\n{Colors.CYAN}Виберіть місто (1-{len(available_cities)}) або 0 для відміни:{Colors.END}")
        try:
            city_choice = int(input(f"{Colors.GREEN}Ваш вибір: {Colors.END}"))
            if 1 <= city_choice <= len(available_cities):
                selected_city = available_cities[city_choice - 1]
                move_to_city_action(fest, selected_city, festival_time)
            elif city_choice == 0:
                return
            else:
                print(f"{Colors.RED}Неправильний вибір!{Colors.END}")
        except ValueError:
            print(f"{Colors.RED}Будь ласка, введіть число!{Colors.END}")
    else:
        print(f"{Colors.RED}Немає доступних міст у цій категорії!{Colors.END}")


def show_city_ratings():
    """Показує рейтинги міст"""
    print(f"\n{Colors.CYAN}=== РЕЙТИНГИ МІСТ ==={Colors.END}")

    rated_cities = [city for city in CITIES if city.festival_rating > 0]
    unrated_cities = [city for city in CITIES if city.festival_rating == 0]

    if rated_cities:
        rated_cities.sort(key=lambda x: x.festival_rating, reverse=True)
        print(f"\n{Colors.GREEN}Оцінені міста:{Colors.END}")
        for city in rated_cities:
            stars = "★" * int(city.festival_rating) + "☆" * (5 - int(city.festival_rating))
            print(f"   {stars} {city.name}, {city.country}")

    if unrated_cities:
        print(f"\n{Colors.YELLOW}Неоцінені міста:{Colors.END}")
        for city in unrated_cities:
            print(f"   ☆☆☆☆☆ {city.name}, {city.country}")


def move_to_city_action(fest, city, festival_time):
    """Переїзд до міста"""
    # Витрати на переїзд
    travel_cost = 300 + city.population // 10000
    fest.add_operational_cost(travel_cost, f"переїзд до {city.name}")

    # Переїзд займає час
    festival_time.advance_time(180)

    # Переміщаємо фестиваль
    visitors = fest.move_to_city(city)
    city.visited = True

    tracker.add_choice("Міста", f"Переїзд до {city.name}", f"Тур до {city.name}, {city.country}")
    tracker.add_consequence(f"Переїзд до {city.name}",
                            f"Нове місто: {city.name} | Відвідувачі: {len(visitors)} | Витрати: ${travel_cost}",
                            f"Нові можливості для продажів!", 10)

    print(f"\n{Colors.GREEN}УСПІШНО ПЕРЕЇХАЛИ ДО {city.name.upper()}!{Colors.END}")
    print(f"{Colors.CYAN}Поточний час: {festival_time.get_current_time()}{Colors.END}")


def ticket_sales_menu(fest, visitors, festival_time):
    """Меню продажу квитків"""
    display_menu("ПРОДАЖ КВИТКІВ", {
        "1": "Продати квитки за $25 (стандарт)",
        "2": "Продати квитки за $15 (знижка)",
        "3": "Продати VIP квитки за $60",
        "4": "Продати всі типи квитків (автоматично)",
        "5": "Переглянути продажі",
        "6": "Повернутися до головного меню"
    })

    choice = get_user_choice(["1", "2", "3", "4", "5", "6"])

    if choice in ["1", "2", "3", "4"]:
        festival_time.advance_time(60)

    if choice == "1":
        tracker.add_choice("Квитки", "1", "Стандартні квитки за $25")
        print(f"\n{Colors.CYAN}Продаж стандартних квитків...{Colors.END}")
        fest.open_ticket_sales(base_price=25.0)
        successful_sales = 0

        for v in visitors:
            success = v.buy_ticket(fest, "General")
            if success:
                successful_sales += 1
                print(f"{Colors.GREEN}{v.full_name} купив квиток{Colors.END}")
            else:
                print(f"{Colors.RED}{v.full_name} не вистачило грошей{Colors.END}")

        tracker.add_consequence("Стандартні квитки за $25",
                                f"Продано {successful_sales} квитків",
                                f"+${successful_sales * 25} до доходу", successful_sales * 2)

    elif choice == "2":
        tracker.add_choice("Квитки", "2", "Знижені квитки за $15")
        print(f"\n{Colors.CYAN}Продаж знижених квитків...{Colors.END}")
        fest.open_ticket_sales(base_price=15.0)
        successful_sales = 0

        for v in visitors:
            success = v.buy_ticket(fest, "General")
            if success:
                successful_sales += 1
                print(f"{Colors.GREEN}{v.full_name} купив квиток{Colors.END}")
            else:
                print(f"{Colors.RED}{v.full_name} не вистачило грошей{Colors.END}")

        tracker.add_consequence("Знижені квитки за $15",
                                f"Продано {successful_sales} квитків",
                                f"+${successful_sales * 15} до доходу", successful_sales)

    elif choice == "3":
        tracker.add_choice("Квитки", "3", "VIP квитки за $60")
        print(f"\n{Colors.CYAN}Продаж VIP квитків...{Colors.END}")
        fest.open_ticket_sales(types={"VIP": 60.0})
        successful_sales = 0

        for v in visitors:
            if fest.payment.balance(v.id) >= 60:
                success = v.buy_ticket(fest, "VIP")
                if success:
                    successful_sales += 1
                    print(f"{Colors.GREEN}{v.full_name} купив VIP квиток!{Colors.END}")
                else:
                    print(f"{Colors.RED}{v.full_name} не вистачило грошей{Colors.END}")
            else:
                print(f"{Colors.YELLOW}{v.full_name} не може дозволити VIP квиток{Colors.END}")

        tracker.add_consequence("VIP квитки за $60",
                                f"Продано {successful_sales} VIP квитків",
                                f"+${successful_sales * 60} до доходу", successful_sales * 3)

    elif choice == "4":
        tracker.add_choice("Квитки", "4", "Автоматичний продаж всіх типів квитків")
        print(f"\n{Colors.CYAN}Автоматичний продаж квитків...{Colors.END}")

        # Розподіляємо відвідувачів по типах квитків
        vip_visitors = [v for v in visitors if fest.payment.balance(v.id) >= 60]
        standard_visitors = [v for v in visitors if fest.payment.balance(v.id) >= 25]
        discount_visitors = [v for v in visitors if fest.payment.balance(v.id) >= 15]

        # Продаємо VIP
        fest.open_ticket_sales(types={"VIP": 60.0})
        vip_sales = 0
        for v in vip_visitors[:2]:
            if v.buy_ticket(fest, "VIP"):
                vip_sales += 1

        # Продаємо стандартні
        fest.open_ticket_sales(base_price=25.0)
        standard_sales = 0
        for v in standard_visitors[:3]:
            if v.buy_ticket(fest, "General"):
                standard_sales += 1

        # Продаємо знижені
        fest.open_ticket_sales(base_price=15.0)
        discount_sales = 0
        for v in discount_visitors:
            if v.buy_ticket(fest, "General"):
                discount_sales += 1

        total_sales = vip_sales + standard_sales + discount_sales
        total_income = vip_sales * 60 + standard_sales * 25 + discount_sales * 15

        tracker.add_consequence("Автоматичний продаж квитків",
                                f"Продано {total_sales} квитків (VIP: {vip_sales}, Станд: {standard_sales}, Зниж: {discount_sales})",
                                f"+${total_income} до доходу", total_sales * 2)

    elif choice == "5":
        print(f"\n{Colors.CYAN}Статистика продажів:{Colors.END}")
        print(f"Квитків продано: {len(fest.tickets_sold)}")
        print(f"Загальний дохід: ${fest.total_revenue():,.2f}")
        print(f"Загальні витрати: ${fest.total_losses():,.2f}")
        print(f"Баланс: ${fest.total_balance():,.2f}")

    pause(2)


def food_and_merch_menu(fest, visitors, vendor, shop, festival_time):
    """Меню їжі та мерчу"""
    display_menu("ЇЖА ТА МЕРЧ", {
        "1": "Продаж їжі",
        "2": "Продаж мерчу",
        "3": "Переглянути меню",
        "4": "Автоматичні продажі",
        "5": "Повернутися до головного меню"
    })

    choice = get_user_choice(["1", "2", "3", "4", "5"])

    if choice == "1":
        festival_time.advance_time(45)
        print(f"\n{Colors.CYAN}Меню їжі:{Colors.END}")
        for item_name, item in vendor.menu.items():
            status = f"{Colors.GREEN}✓{Colors.END}" if item.is_available() else f"{Colors.RED}✗{Colors.END}"
            print(f"   {status} {item_name} - ${item.price:.2f} (Залишок: {item.stock})")

        item_choice = input(f"\n{Colors.GREEN}Введіть назву їжі: {Colors.END}").strip()
        successful_sales = 0

        for v in visitors[:5]:
            if v.buy_food(vendor, item_choice, fest):
                successful_sales += 1
                print(f"{Colors.GREEN}{v.full_name} купив {item_choice}{Colors.END}")
            else:
                print(f"{Colors.RED}{v.full_name} не зміг купити {item_choice}{Colors.END}")

        tracker.add_consequence(f"Продаж їжі: {item_choice}",
                                f"Продано {successful_sales} одиниць",
                                f"+${successful_sales * vendor.menu[item_choice].price if item_choice in vendor.menu else 0} до доходу",
                                successful_sales)

    elif choice == "2":
        festival_time.advance_time(45)
        print(f"\n{Colors.CYAN}Мерч:{Colors.END}")
        for item_name, item in shop.inventory.items():
            status = f"{Colors.GREEN}✓{Colors.END}" if item.is_available() else f"{Colors.RED}✗{Colors.END}"
            print(f"   {status} {item_name} - ${item.price:.2f} (Залишок: {item.stock})")

        item_choice = input(f"\n{Colors.GREEN}Введіть назву мерчу: {Colors.END}").strip()
        successful_sales = 0

        for v in visitors[:3]:
            if shop.sell(item_choice, 1) > 0:
                successful_sales += 1
                print(f"{Colors.GREEN}{v.full_name} купив {item_choice}{Colors.END}")
            else:
                print(f"{Colors.RED}{v.full_name} не зміг купити {item_choice}{Colors.END}")

        tracker.add_consequence(f"Продаж мерчу: {item_choice}",
                                f"Продано {successful_sales} одиниць",
                                "Дохід від мерчу",
                                successful_sales * 2)

    elif choice == "3":
        print(f"\n{Colors.CYAN}Повне меню:{Colors.END}")
        print(f"\n{Colors.GREEN}Їжа:{Colors.END}")
        for item_name, item in vendor.menu.items():
            print(f"   {item_name} - ${item.price:.2f} (Залишок: {item.stock}, Продано: {item.sold})")

        print(f"\n{Colors.BLUE}Мерч:{Colors.END}")
        for item_name, item in shop.inventory.items():
            print(f"   {item_name} - ${item.price:.2f} (Залишок: {item.stock}, Продано: {item.sold})")

    elif choice == "4":
        festival_time.advance_time(60)
        print(f"\n{Colors.CYAN}Автоматичні продажі...{Colors.END}")

        food_sales = 0
        merch_sales = 0

        # Автоматичні продажі їжі
        for v in visitors[:8]:
            available_food = [name for name, item in vendor.menu.items() if item.is_available()]
            if available_food and random.random() < 0.6:
                food_item = random.choice(available_food)
                if v.buy_food(vendor, food_item, fest):
                    food_sales += 1

        # Автоматичні продажі мерчу
        for v in visitors[:4]:
            available_merch = [name for name, item in shop.inventory.items() if item.is_available()]
            if available_merch and random.random() < 0.3:
                merch_item = random.choice(available_merch)
                if shop.sell(merch_item, 1) > 0:
                    merch_sales += 1

        tracker.add_consequence("Автоматичні продажі",
                                f"Продано їжі: {food_sales}, мерчу: {merch_sales}",
                                "Пасивний дохід",
                                (food_sales + merch_sales) * 2)

    pause(2)


def concert_menu(fest, weather, festival_time):
    """Меню концертів"""
    display_menu("КОНЦЕРТИ", {
        "1": "Переглянути артистів",
        "2": "Організувати концерт",
        "3": "Відпочинок артистів",
        "4": "Розклад виступів",
        "5": "Повернутися до головного меню"
    })

    choice = get_user_choice(["1", "2", "3", "4", "5"])

    if choice == "1":
        print(f"\n{Colors.CYAN}Доступні артисти:{Colors.END}")
        for artist_id, artist in fest.artists.items():
            energy_color = Colors.GREEN if artist.energy > 70 else Colors.YELLOW if artist.energy > 30 else Colors.RED
            print(f"   {artist.full_name}")
            print(f"      Жанр: {artist.genre}")
            print(f"      Популярність: {artist.popularity}/100")
            print(f"      {energy_color}Енергія: {artist.energy}/100{Colors.END}")
            print(f"      Гонорар: ${artist.fee:,.2f}")
            print(f"      Пісні: {', '.join(artist.get_setlist())}")
            print()

    elif choice == "2":
        festival_time.advance_time(120)

        if not fest.artists:
            print(f"{Colors.RED}Немає доступних артистів!{Colors.END}")
            return

        print(f"\n{Colors.CYAN}Вибір артиста для концерту:{Colors.END}")
        artists_list = list(fest.artists.values())
        for i, artist in enumerate(artists_list, 1):
            energy_emoji = "🔋" if artist.energy > 70 else "🟡" if artist.energy > 30 else "🔴"
            print(f"   {i}. {artist.full_name} ({artist.genre}) Енергія: {artist.energy}%")

        try:
            artist_choice = int(input(f"\n{Colors.GREEN}Виберіть артиста (1-{len(artists_list)}): {Colors.END}"))
            if 1 <= artist_choice <= len(artists_list):
                selected_artist = artists_list[artist_choice - 1]

                # Перевірка погоди
                if weather.is_bad():
                    print(f"{Colors.RED}Погода занадто погана для концерту! {weather.get_weather_info()}{Colors.END}")
                    tracker.add_consequence(f"Спроба концерту {selected_artist.full_name}",
                                            "Відмінено через погоду",
                                            "Негативний вплив", -5)
                    return

                # Організація концерту
                visitors = list(fest.visitors.values())
                success = fest.organize_concert(selected_artist, visitors)

                if success:
                    # Оновлюємо рейтинг міста
                    if fest.current_city:
                        avg_satisfaction = sum(v.satisfaction for v in visitors) / len(visitors)
                        fest.current_city.rate_festival(avg_satisfaction)

            else:
                print(f"{Colors.RED}Неправильний вибір!{Colors.END}")
        except ValueError:
            print(f"{Colors.RED}Будь ласка, введіть число!{Colors.END}")

    elif choice == "3":
        festival_time.advance_time(60)
        print(f"\n{Colors.CYAN}Відпочинок артистів{Colors.END}")

        for artist in fest.artists.values():
            old_energy = artist.energy
            artist.rest()
            print(f"   {artist.full_name}: {old_energy}% → {artist.energy}% енергії")

        tracker.add_consequence("Відпочинок артистів",
                                "Всі артисти відпочили",
                                "Покращена готовність до виступів", 10)

    elif choice == "4":
        print(f"\n{Colors.CYAN}Розклад виступів:{Colors.END}")
        upcoming = fest.schedule.get_upcoming()
        if not upcoming:
            print(f"   {Colors.YELLOW}Немає запланованих виступів{Colors.END}")
        else:
            for perf in upcoming:
                status = f"{Colors.GREEN}✓{Colors.END}" if perf.started else f"{Colors.YELLOW}⏳{Colors.END}"
                print(f"   {status} {perf.artist.full_name} на {perf.stage.name}")

    pause(2)


def financial_menu(fest, festival_time):
    """Фінансове меню"""
    display_menu("ФІНАНСИ", {
        "1": "Детальна статистика",
        "2": "Пошук спонсорів",
        "3": "Перевірити баланс",
        "4": "Фінансовий звіт",
        "5": "Повернутися до головного меню"
    })

    choice = get_user_choice(["1", "2", "3", "4", "5"])

    if choice == "1":
        tracker.show_festival_state()

    elif choice == "2":
        festival_time.advance_time(30)
        print(f"\n{Colors.CYAN}Пошук спонсорів...{Colors.END}")

        sponsor_chance = random.random()
        if sponsor_chance > 0.7:
            sponsor_amount = random.randint(500, 2000)
            sponsors = ["TechCorp", "Global Music", "City Council", "Local Business"]
            sponsor_name = random.choice(sponsors)

            fest.add_sponsor_money(sponsor_amount, sponsor_name)
            tracker.add_consequence("Пошук спонсорів",
                                    f"Знайдено спонсора: {sponsor_name}",
                                    f"+${sponsor_amount} до бюджету", 20)
            level_system.add_experience(25, "знаходження спонсора")
        else:
            print(f"{Colors.YELLOW}Не вдалося знайти спонсора на цей раз{Colors.END}")
            tracker.add_consequence("Пошук спонсорів",
                                    "Не вдалося знайти спонсора",
                                    "Без змін", -5)

    elif choice == "3":
        print(f"\n{Colors.CYAN}Фінансовий баланс:{Colors.END}")
        print(f"Загальний дохід: ${fest.total_revenue():,.2f}")
        print(f"Загальні витрати: ${fest.total_losses():,.2f}")
        print(f"Поточний баланс: ${fest.total_balance():,.2f}")

        print(f"\n{Colors.RED}Деталі витрат:{Colors.END}")
        print(f"   Гонорари артистів: ${fest.artist_fees:,.2f}")
        print(f"   Операційні витрати: ${fest.operational_costs:,.2f}")

    elif choice == "4":
        festival_time.advance_time(15)
        print(f"\n{Colors.CYAN}Фінансовий звіт:{Colors.END}")

        revenue_sources = {
            "Квитки": sum(t.price for t in fest.tickets_sold),
            "Їжа": sum(v.daily_income for v in fest.vendors.values()),
            "Мерч": sum(s.sales for s in fest.shops.values()),
            "Спонсори": fest._budget
        }

        for source, amount in revenue_sources.items():
            if amount > 0:
                percentage = (amount / fest.total_revenue()) * 100
                print(f"   {source}: ${amount:,.2f} ({percentage:.1f}%)")

    pause(2)


def emergency_menu(ems, fest, festival_time):
    """Меню екстрених ситуацій"""
    display_menu("ЕКСТРЕНІ СИТУАЦІЇ", {
        "1": "Перевірити безпеку",
        "2": "Обробити інцидент",
        "3": "Статистика безпеки",
        "4": "Повернутися до головного меню"
    })

    choice = get_user_choice(["1", "2", "3", "4"])

    if choice == "1":
        festival_time.advance_time(30)
        incident = ems.check_incident(upgrade_system)

        if incident:
            print(f"{Colors.RED}Виявлено інцидент! ID: {incident['id']}{Colors.END}")
            tracker.add_consequence("Перевірка безпеки",
                                    f"Виявлено інцидент {incident['id']}",
                                    "Потрібне втручання", -10)
        else:
            print(f"{Colors.GREEN}Все спокійно, інцидентів немає{Colors.END}")
            tracker.add_consequence("Перевірка безпеки",
                                    "Жодних інцидентів",
                                    "Хороша безпека", 5)

    elif choice == "2":
        festival_time.advance_time(45)
        active_incidents = [inc for inc in ems.calls if not inc["handled"]]

        if not active_incidents:
            print(f"{Colors.GREEN}Немає активних інцидентів для обробки{Colors.END}")
            return

        print(f"\n{Colors.RED}Активні інциденти:{Colors.END}")
        for i, inc in enumerate(active_incidents, 1):
            print(f"   {i}. Інцидент {inc['id']}")

        try:
            inc_choice = int(
                input(f"\n{Colors.GREEN}Виберіть інцидент для обробки (1-{len(active_incidents)}): {Colors.END}"))
            if 1 <= inc_choice <= len(active_incidents):
                incident = active_incidents[inc_choice - 1]
                if ems.dispatch(incident):
                    print(f"{Colors.GREEN}Інцидент {incident['id']} успішно оброблено{Colors.END}")
                    tracker.add_consequence(f"Обробка інциденту {incident['id']}",
                                            "Інцидент усунено",
                                            "Відновлено безпеку", 15)
                    level_system.add_experience(20, "усунення інциденту")
                else:
                    print(f"{Colors.RED}Не вдалося обробити інцидент{Colors.END}")
            else:
                print(f"{Colors.RED}Неправильний вибір!{Colors.END}")
        except ValueError:
            print(f"{Colors.RED}Будь ласка, введіть число!{Colors.END}")

    elif choice == "3":
        print(f"\n{Colors.CYAN}Статистика безпеки:{Colors.END}")
        total_incidents = len(ems.calls)
        handled_incidents = len([inc for inc in ems.calls if inc["handled"]])
        success_rate = (handled_incidents / total_incidents * 100) if total_incidents > 0 else 100

        print(f"   Всього інцидентів: {total_incidents}")
        print(f"   Оброблено: {handled_incidents}")
        print(f"   Успішність: {success_rate:.1f}%")

        if success_rate > 80:
            print(f"   {Colors.GREEN}Відмінна робота служби безпеки!{Colors.END}")
        elif success_rate > 60:
            print(f"   {Colors.YELLOW}Безпека на прийнятному рівні{Colors.END}")
        else:
            print(f"   {Colors.RED}Потрібно покращити безпеку!{Colors.END}")

    pause(2)


def upgrades_menu(fest):
    """Меню вдосконалень"""
    display_menu("ВДОСКОНАЛЕННЯ", {
        "1": "Магазин вдосконалень",
        "2": "Статус вдосконалень",
        "3": "Поради щодо вдосконалень",
        "4": "Повернутися до головного меню"
    })

    choice = get_user_choice(["1", "2", "3", "4"])

    if choice == "1":
        available_upgrades = upgrade_system.show_upgrades(fest.total_balance())
        if available_upgrades:
            try:
                upgrade_choice = int(
                    input(f"\n{Colors.GREEN}Виберіть вдосконалення (1-{len(available_upgrades)}): {Colors.END}"))
                if 1 <= upgrade_choice <= len(available_upgrades):
                    upgrade_id, upgrade = available_upgrades[upgrade_choice - 1]
                    upgrade_system.purchase_upgrade(upgrade_id, fest)
                    level_system.add_experience(30, "покупка вдосконалення")
                else:
                    print(f"{Colors.RED}Неправильний вибір!{Colors.END}")
            except ValueError:
                print(f"{Colors.RED}Будь ласка, введіть число!{Colors.END}")

    elif choice == "2":
        upgrade_system.get_upgrade_status()

    elif choice == "3":
        print(f"\n{Colors.CYAN}Поради щодо вдосконалень:{Colors.END}")
        print(f"   {Colors.GREEN}Звукова система{Colors.END} - покращує задоволення відвідувачів")
        print(f"   {Colors.BLUE}Освітлення{Colors.END} - збільшує продажі квитків")
        print(f"   {Colors.YELLOW}Якість їжі{Colors.END} - покращує продажі їжі")
        print(f"   {Colors.PURPLE}Дизайн мерчу{Colors.END} - збільшує продажі мерчу")
        print(f"   {Colors.RED}Безпека{Colors.END} - зменшує інциденти")
        print(f"   {Colors.CYAN}Маркетинг{Colors.END} - збільшує кількість відвідувачів")
        print(f"\n{Colors.YELLOW}Рада: Спочатку вдосконалюйте те, що приносить найбільше доходу!{Colors.END}")

    pause(2)


def update_visitor_satisfaction(visitors):
    """Оновлює задоволення відвідувачів"""
    happy = sum(1 for v in visitors if v.satisfaction >= 70)
    sad = sum(1 for v in visitors if v.satisfaction < 50)

    tracker.update_state("visitors_happy", happy)
    tracker.update_state("visitors_sad", sad)

    # Автоматичне оновлення енергії
    for v in visitors:
        v.energy = max(0, v.energy - 5)


def main_menu():
    """Головна функція гри"""
    clear_screen()
    print(f"{Colors.CYAN}========================================{Colors.END}")
    print(f"{Colors.YELLOW}МУЗИЧНИЙ ФЕСТИВАЛЬ ТУР{Colors.END}")
    print(f"{Colors.CYAN}========================================{Colors.END}")

    input(f"\n{Colors.YELLOW}Натисніть Enter для початку гри...{Colors.END}")

    fest, visitors, vendor, shop = setup_festival()
    festival_time = FestivalTime(datetime.now(), duration_days=30)
    weather = Weather()
    weather.randomize()
    ems = EmergencyService()

    current_visitors = visitors

    while not festival_time.is_festival_over():
        clear_screen()
        update_visitor_satisfaction(current_visitors)

        # Перевірка досягнень
        achievement_system.check_achievements(tracker.festival_state)

        print(f"\n{Colors.CYAN}========================================{Colors.END}")
        print(f"{Colors.YELLOW}МУЗИЧНИЙ ФЕСТИВАЛЬ ТУР - {festival_time.get_current_time()}{Colors.END}")
        print(f"{Colors.GREEN}Місто: {fest.location}{Colors.END}")
        print(f"{Colors.BLUE}Час: {festival_time.get_time_of_day()} | {festival_time.season}{Colors.END}")
        print(f"{Colors.CYAN}Погода: {weather.get_weather_info()}{Colors.END}")
        level_system.show_level_info()
        print(f"{Colors.CYAN}========================================{Colors.END}")

        # Головне меню
        display_menu("ГОЛОВНЕ МЕНЮ", {
            "1": "Продаж квитків",
            "2": "Їжа та мерч",
            "3": "Концерт",
            "4": "Фінанси",
            "5": "Екстрені ситуації",
            "6": "Переїхати до нового міста",
            "7": "Вдосконалення",
            "8": "Звіти та статистика",
            "9": "Досягнення",
            "0": "Ігрова інформація",
            "X": "Завершити тур"
        })

        choice = get_user_choice(["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "X"])

        if choice == "1":
            ticket_sales_menu(fest, current_visitors, festival_time)
        elif choice == "2":
            food_and_merch_menu(fest, current_visitors, vendor, shop, festival_time)
        elif choice == "3":
            concert_menu(fest, weather, festival_time)
        elif choice == "4":
            financial_menu(fest, festival_time)
        elif choice == "5":
            emergency_menu(ems, fest, festival_time)
        elif choice == "6":
            cities_menu(fest, festival_time)
            # Оновлюємо поточних відвідувачів після переїзду
            current_visitors = list(fest.visitors.values())
        elif choice == "7":
            upgrades_menu(fest)
        elif choice == "8":
            print(f"\n{Colors.CYAN}Детальна статистика:{Colors.END}")
            tracker.show_festival_state()
            pause(4)
        elif choice == "9":
            achievement_system.show_achievements()
            pause(3)
        elif choice == "0":
            print(f"\n{Colors.CYAN}Ігрова інформація:{Colors.END}")
            level_system.show_level_info()
            print(f"\n{Colors.GREEN}Поточний баланс: ${fest.total_balance():,.2f}{Colors.END}")
            print(f"{Colors.BLUE}Очки гри: {tracker.score}{Colors.END}")
            print(
                f"{Colors.YELLOW}Очки досвіду: {level_system.experience}/{level_system.experience_to_next_level}{Colors.END}")
            print(f"{Colors.PURPLE}RP очки: {achievement_system.total_reward_points}{Colors.END}")
            pause(3)
        elif choice == "X":
            confirm = input(f"\n{Colors.RED}Ви впевнені, що хочете завершити тур? (y/N): {Colors.END}").strip().lower()
            if confirm == 'y':
                break

        # Просування часу після кожної дії
        new_day = festival_time.advance_time()
        if new_day:
            print(f"\n{Colors.YELLOW}Настав новий день! День {festival_time.current_day}{Colors.END}")

            # Оновлення погоди
            weather.randomize()
            print(f"{Colors.CYAN}Нова погода: {weather.get_weather_info()}{Colors.END}")

            # Досвід за кожен день
            level_system.add_experience(10, "новий день")

            # Автоматичний дохід від вдосконалень
            passive_income = len(fest.tickets_sold) * 2
            if passive_income > 0:
                fest.add_sponsor_money(passive_income, "Пасивний дохід")
                print(f"{Colors.GREEN}Пасивний дохід: ${passive_income:,.2f}{Colors.END}")

        pause(1)

    # Фінальний звіт
    clear_screen()
    print(f"\n{Colors.CYAN}========================================{Colors.END}")
    print(f"{Colors.YELLOW}ФІНАЛЬНИЙ ЗВІТ ТУРУ{Colors.END}")
    print(f"{Colors.CYAN}========================================{Colors.END}")

    tracker.show_festival_state()
    achievement_system.show_achievements()
    level_system.show_level_info()

    balance = fest.total_balance()
    cities_visited = tracker.festival_state['cities_visited']
    festival_rating = tracker.calculate_festival_rating()

    print(f"\n{Colors.CYAN}========================================{Colors.END}")
    print(f"{Colors.YELLOW}РЕЗУЛЬТАТИ ТУРУ{Colors.END}")
    print(f"{Colors.CYAN}========================================{Colors.END}")

    if balance < -1000:
        print(f"{Colors.RED}Тур закінчився з катастрофічними збитками: ${abs(balance):,.2f}{Colors.END}")
    elif balance < 0:
        print(f"{Colors.YELLOW}Тур майже окупився: ${balance:,.2f}{Colors.END}")
    elif balance < 5000:
        print(f"{Colors.GREEN}Тур приніс прибуток: ${balance:,.2f}{Colors.END}")
    else:
        print(f"{Colors.BLUE}Тур приніс відмінний прибуток: ${balance:,.2f}{Colors.END}")

    print(f"{Colors.CYAN}Відвідано міст: {cities_visited}{Colors.END}")
    print(f"{Colors.YELLOW}Фінальний рейтинг: {festival_rating:.1f}/5{Colors.END}")
    print(f"\n{Colors.YELLOW}Дякуємо за гру! До наступного туру!{Colors.END}")


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}До побачення!{Colors.END}")
    except Exception as e:
        print(f"\n{Colors.RED}Сталася помилка: {e}{Colors.END}")