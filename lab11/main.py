import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path(__file__).parent / Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

# Задание 1-2
figure, axis = plt.subplots(figsize=(8, 4))
axis.plot(days, visitors, marker="o", linewidth=2, color="blue")
axis.set_title("Посещения библиотеки за неделю")
axis.set_xlabel("День недели")
axis.set_ylabel("Посетители, чел.")
axis.grid(True)
figure.tight_layout()
figure.savefig(charts / "01_library.png")
plt.close(figure)

figure, axis = plt.subplots(figsize=(8, 4))
bars = axis.bar(courses, students, color="orange")
axis.bar_label(bars)
axis.set_title("Запись на факультативы")
axis.set_xlabel("Факультатив")
axis.set_ylabel("Студенты, чел.")
axis.set_ylim(0, 40)
figure.tight_layout()
figure.savefig(charts / "02_courses.png")
plt.close(figure)

# Задание 3-4
travel_minutes = np.array(
    [
        8,
        10,
        12,
        12,
        14,
        15,
        15,
        16,
        17,
        18,
        18,
        19,
        20,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        28,
        30,
        32,
        35,
        37,
        40,
        42,
        45,
        48,
        52,
    ]
)

figure, axis = plt.subplots(figsize=(8, 4))
axis.hist(travel_minutes, bins=6, color="green", edgecolor="black")
axis.set_title("Время на дорогу до университета")
axis.set_xlabel("Время, мин")
axis.set_ylabel("Число студентов")
axis.yaxis.grid(True)
figure.tight_layout()
figure.savefig(charts / "03_travel_time.png")
plt.close(figure)

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

figure, axis = plt.subplots(figsize=(8, 4))
axis.scatter(study_hours, test_score, s=70, alpha=0.7, color="red")
axis.set_title("Подготовка и результат теста")
axis.set_xlabel("Подготовка, часы")
axis.set_ylabel("Баллы")
figure.tight_layout()
figure.savefig(charts / "04_study_score.png")
plt.close(figure)

# 5-6
figure, axis = plt.subplots(1, 2, figsize=(12, 4))

axis[0].plot(days, visitors, marker="o", linewidth=2, color="blue")
axis[0].set_title("Посещения библиотеки")
axis[0].set_xlabel("День недели")
axis[0].set_ylabel("Посетители, чел.")
axis[0].grid(True)

bars2 = axis[1].bar(courses, students, color="orange")
axis[1].bar_label(bars2, padding=3)
axis[1].set_title("Запись на факультативы")
axis[1].set_xlabel("Факультатив")
axis[1].set_ylabel("Студенты, чел.")
axis[1].set_ylim(0, 40)

figure.suptitle("Данные студенческого кампуса")
figure.tight_layout()
figure.savefig(charts / "05_two_panels.png")
plt.close(figure)
