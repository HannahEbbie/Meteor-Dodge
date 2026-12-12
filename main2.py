import pygame
import random

pygame.init()
W, H = 700, 500
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Meteor Dodge - Balanced Edition")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

class Meteor(pygame.sprite.Sprite):
    def __init__(self, speed):
        super().__init__()
        self.radius = random.randint(15, 30)
        
        self.collision_radius = self.radius * 0.75 
        
        self.image = pygame.Surface((self.radius * 2, self.radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 120, 60), (self.radius, self.radius), self.radius)
        pygame.draw.circle(self.image, (255, 180, 80), (self.radius - 5, self.radius - 4), self.radius // 3)
        
        self.rect = self.image.get_rect()
        self.reset_position([])
        self.speed = speed

    def reset_position(self, existing_x_positions):
        while True:
            potential_x = random.randint(20, W - 20 - (self.radius * 2))
            
            if all(abs(potential_x - x) > 80 for x in existing_x_positions):
                self.rect.x = potential_x
                break
                
        self.rect.y = random.randint(-400, -40)

    def update(self):
        self.rect.y += self.speed


def reset_game():
    global px, py, score, base_speed, game_over, lives, invincibility_timer, meteor_group
    px = W // 2
    py = H - 50
    score = 0
    base_speed = 3.5  
    lives = 3         
    invincibility_timer = 0
    game_over = False
    
    meteor_group = pygame.sprite.Group()
    spawned_x = []
    for _ in range(5):  
        m = Meteor(base_speed)
        m.reset_position(spawned_x)
        spawned_x.append(m.rect.x)
        meteor_group.add(m)

reset_game()
running = True


while running:
    clock.tick(60)
    
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            reset_game()

    
    if invincibility_timer > 0:
        invincibility_timer -= 1

    
    if not game_over:
        keys = pygame.key.get_pressed()
        
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            px -= 8
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            px += 8
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            py -= 6
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            py += 6
        
        
        px = max(20, min(W - 20, px))
        py = max(100, min(H - 30, py)) 
        player_center = (px, py)
        player_collision_radius = 12  


        meteor_group.update()

        
        active_xs = [m.rect.x for m in meteor_group if m.rect.bottom < H]
        for meteor in meteor_group:
            if meteor.rect.top > H:
                meteor.reset_position(active_xs)
                score += 1
                
                
                if score % 5 == 0 and base_speed < 8:
                    base_speed += 0.3
                    for m in meteor_group:
                        m.speed = base_speed

            #
            if invincibility_timer == 0:
                distance = pygame.math.Vector2(player_center).distance_to(meteor.rect.center)
                if distance < (player_collision_radius + meteor.collision_radius): 
                    lives -= 1
                    if lives <= 0:
                        game_over = True
                    else:
                        invincibility_timer = 90  


    screen.fill((10, 10, 25))

    
    for i in range(60):
        pygame.draw.circle(screen, (180, 180, 220), ((i * 73) % W, (i * 41) % H), 1)

    
    meteor_group.draw(screen)

    
    if invincibility_timer == 0 or (invincibility_timer // 5) % 2 == 0:
        pygame.draw.polygon(screen, (0, 255, 180), [
            (px, py - 20),
            (px - 18, py + 20),
            (px + 18, py + 20),
        ])

    
    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (15, 15))
    
  
    shields_text = "Shields: " + "⚡" * lives if lives > 0 else "Shields: DOWN"
    screen.blit(font.render(shields_text, True, (0, 220, 255)), (W - 180, 15))

    if game_over:
        t1 = font.render("GAME OVER", True, (255, 70, 70))
        t2 = font.render("Press R to Restart", True, (255, 255, 255))
        screen.blit(t1, (W // 2 - t1.get_width() // 2, 200))
        screen.blit(t2, (W // 2 - t2.get_width() // 2, 240))

    pygame.display.flip()

pygame.quit()