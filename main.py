import pygame
import time
import random

# Инициализация
pygame.init()

# Настройки экрана
info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Клавиатурный тренажер (Фокусный режим)")

# Цвета
WHITE = (245, 245, 245)
BLACK = (30, 30, 30)
GREEN = (50, 180, 50)
GRAY = (180, 180, 180)
FOCUS_COLOR = (0, 120, 215)  # Цвет линии фокуса

# Шрифты
font = pygame.font.SysFont("Consolas", 80)  # Крупный шрифт
small_font = pygame.font.SysFont("Arial", 30)

texts = [
    "python programming is fun and powerful",
    "the quick brown fox jumps over the lazy dog",
    "программирование на питоне это искусство",
    "быстрый бурый лис прыгает через собаку",
    "практика путь к совершенству",
    "ошибка это просто возможность начать заново",
    "технологии меняют мир каждый день"
]


def reset_game():
    return random.choice(texts), "", 0, 0, None, 0


target_text, user_text, current_index, errors, start_time, wpm = reset_game()

running = True
clock = pygame.time.Clock()

# Центр фокуса
FOCUS_X = WIDTH // 2
TARGET_Y = HEIGHT // 2

while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_RETURN:
                target_text, user_text, current_index, errors, start_time, wpm = reset_game()
                continue

            if current_index < len(target_text):
                if start_time is None:
                    start_time = time.time()

                if event.unicode == target_text[current_index]:
                    user_text += event.unicode
                    current_index += 1
                elif event.key not in (pygame.K_LSHIFT, pygame.K_RSHIFT, pygame.K_CAPSLOCK, pygame.K_RETURN):
                    errors += 1

    # Расчет скорости
    if start_time and current_index > 0:
        total_time = (time.time() - start_time) / 60
        wpm = round((current_index / 5) / total_time) if total_time > 0 else 0

    # ЛОГИКА ДВИЖЕНИЯ ТЕКСТА
    # Вычисляем ширину набранного текста, чтобы понять, насколько сдвинуть всю строку
    offset_x = font.size(target_text[:current_index])[0]

    # Рисуем "целевой" серый текст со смещениемё
    gray_img = font.render(target_text, True, GRAY)
    screen.blit(gray_img, (FOCUS_X - offset_x, TARGET_Y))

    # Рисуем "правильный" зеленый текст поверх
    green_img = font.render(user_text, True, GREEN)
    screen.blit(green_img, (FOCUS_X - offset_x, TARGET_Y))

    # Рисуем линию фокуса (куда нужно смотреть)
    pygame.draw.line(screen, FOCUS_X + 2, (FOCUS_X, TARGET_Y - 20), (FOCUS_X, TARGET_Y + 100), 5)

    # Статистика
    stats_text = f"Ошибки: {errors}   WPM: {wpm}   [ESC]-Выход [ENTER]-Новая фраза"
    stats_img = small_font.render(stats_text, True, BLACK)
    screen.blit(stats_img, (50, 50))

    # Если закончили
    if current_index == len(target_text):
        msg = small_font.render("ГОТОВО! Нажми ENTER для продолжения", True, FOCUS_COLOR)
        screen.blit(msg, (WIDTH // 2 - msg.get_width() // 2, TARGET_Y + 150))

    pygame.display.flip()
    clock.tick(60)
# буль буль
pygame.quit()