import pygame
import sys
WIDTH, HEIGHT = 800, 600
FPS = 60

WHITE = (240, 240, 240)
BLUE = (100, 180, 255)
RED = (255, 120, 120)
BLACK = (20, 20, 20)


# 바 클래스

class Bar:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2 - 60, HEIGHT - 40, 120, 15)
        self.speed = 8

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

        self.rect.x = max(0, min(WIDTH - self.rect.width, self.rect.x))

    def draw(self, screen):
        pygame.draw.rect(screen, WHITE, self.rect)



# 볼 클래스

class Ball:
    def __init__(self):
        self.radius = 8
        self.rect = pygame.Rect(0, 0, self.radius * 2, self.radius * 2)
        self.reset()

    def reset(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.vx = 5
        self.vy = -5
        self.update_rect()

    def update_rect(self):
        self.rect.x = int(self.x - self.radius)
        self.rect.y = int(self.y - self.radius)

    def move(self):
        self.x += self.vx
        self.y += self.vy

        if self.x <= self.radius or self.x >= WIDTH - self.radius:
            self.vx *= -1
        if self.y <= self.radius:
            self.vy *= -1

        self.update_rect()  
    def draw(self, screen):
        pygame.draw.circle(
            screen,
            WHITE,
            (int(self.x), int(self.y)),
            self.radius
        )



# 벽돌 클래스

class Brick:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 70, 25)

    def draw(self, screen):
        pygame.draw.rect(screen, BLUE, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)



# 메인 함수

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("벽돌깨기")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 36)

    bar = Bar()
    ball = Ball()

    # 벽돌
    bricks = []
    for row in range(5):
        for col in range(10):
            bricks.append(Brick(60 + col * 70, 60 + row * 35))

    score = 0
    running = True

    while running:
        clock.tick(FPS)

        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        bar.move(keys)
        ball.move()

        # 충돌
        if ball.rect.colliderect(bar.rect):
            ball.vy *= -1
            ball.y = bar.rect.top - ball.radius

        # 벽돌 
        for brick in bricks[:]:
            if ball.rect.colliderect(brick.rect):
                bricks.remove(brick)
                ball.vy *= -1
                score += 10
                break

        # 바닥에 가면 리셋
        if ball.y > HEIGHT:
            ball.reset()

        # 그리기
        screen.fill(BLACK)
        bar.draw(screen)
        ball.draw(screen)

        for brick in bricks:
            brick.draw(screen)

        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (20, 10))

        pygame.display.flip()


if __name__ == "__main__":
    main()
