import pygame
from settings import WIDTH, HEIGHT, FPS, BG_COLOR, TEXT_COLOR, WIN_SCORE
from player import Player
from entities import Coin, Enemy


def draw_hud(surface, font, score, status):
    score_text = font.render(f"Score: {score} / {WIN_SCORE}", True, TEXT_COLOR)
    surface.blit(score_text, (15, 15))

    if status == "win":
        msg = font.render("ΝΙΚΗΣΕΣ! Πατα R για επανεκκινηση", True, (120, 240, 140))
        surface.blit(msg, (WIDTH // 2 - msg.get_width() // 2, HEIGHT // 2))
    elif status == "lose":
        msg = font.render("ΕΧΑΣΕΣ! Πατα R για επανεκκινηση", True, (255, 120, 120))
        surface.blit(msg, (WIDTH // 2 - msg.get_width() // 2, HEIGHT // 2))


def create_game_state():
    player = Player(WIDTH // 2 - 20, HEIGHT // 2 - 20)
    coins = [Coin() for _ in range(3)]
    enemies = [Enemy(100, 100), Enemy(650, 450)]
    return player, coins, enemies, 0, "playing"


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("2D Pygame Project")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 36)

    player, coins, enemies, score, status = create_game_state()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r and status != "playing":
                player, coins, enemies, score, status = create_game_state()

        if status == "playing":
            keys = pygame.key.get_pressed()
            player.move(keys)

            for enemy in enemies:
                enemy.update()
                if player.rect.colliderect(enemy.rect):
                    status = "lose"

            for coin in coins:
                if player.rect.colliderect(coin.rect):
                    score += 1
                    coin.respawn()
                    if score >= WIN_SCORE:
                        status = "win"

        screen.fill(BG_COLOR)
        player.draw(screen)
        for coin in coins:
            coin.draw(screen)
        for enemy in enemies:
            enemy.draw(screen)
        draw_hud(screen, font, score, status)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
