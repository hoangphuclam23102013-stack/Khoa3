import pygame, sys, random
pygame.init()
scr_width = 800
scr_height = 600
player_size = 50
player_speed = 1
e_size = 30
e_speed = 0.5
e_count = 5
player_pos = [scr_width/2, scr_height - player_size]
e_list = []
for _ in range(e_count):
    x = random.randint(0,scr_width-e_size)
    y = random.randint(-100,0)
    speed = e_speed + random.uniform(0, 1)
    e_list.append([x,y,speed])
scr = pygame.display.set_mode((scr_width, scr_height))
pygame.display.set_caption("Game xe dua")
font = pygame.font.SysFont("Arial", 55, True, True)
def draw_ojb():
    scr.fill((0,0,0))
    pygame.draw.rect(scr, (255,255,255), [player_pos[0], player_pos[1], player_size, player_size])
    for ep in e_list:
        pygame.draw.rect(scr, (255,0,0), [ep[0], ep[1], e_size, e_size])
def Update_e():
    for ep in e_list:
        ep[1] += ep[2]
        if ep[1] > scr_height:
            ep[0] = random.randint(0, scr_width - e_size)
            ep[1] = random.randint(-100, 0)
            ep[2] = e_speed + random.uniform(0, 0.01)
def va_cham(dt1,dt2):
    dt1_x, dt1_y = dt1[0], dt1[1]
    dt2_x, dt2_y = dt2[0], dt2[1]
    if dt2_x <= dt1_x < dt2_x + e_size or dt1_x <= dt2_x < dt1_x + player_size:
        if dt2_y <= dt1_y < dt2_y + e_size or dt1_y <= dt2_y < dt1_y + player_size:
            return True
    return False
def test_va_cham():
    for e_pos in e_list:
        if va_cham(player_pos,e_pos):
            return True
    return False
frame = 0
score = 0
game_over = False
clock = pygame.time.Clock()
while True:
    while game_over:
        scr.fill((0,0,255))
        font = pygame.font.SysFont(None, 30)
        text = font.render('Thua roi! Diem: '+str(score)+'Nhan R de choi lai!', 1, (255,255,255))
        text_rect = text.get_rect()
        text_rect.center = (400,300)
        scr.blit(text, text_rect)
        pygame.display.update()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_r:
                    game_over = False
                    score = 0
                    player_pos = [scr_width/2, scr_height - player_size]
                    e_list = []
                    for _ in range(e_count):
                        x = random.randint(0,scr_width-e_size)
                        y = random.randint(-100,0)
                        speed = e_speed + random.uniform(0, 1)
                        e_list.append([x, y, speed])
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    key = pygame.key.get_pressed()
    if key[pygame.K_LEFT] and player_pos[0] > 0:
        player_pos[0] -= player_speed
    if key[pygame.K_RIGHT] and player_pos[0] < scr_width-player_size:
        player_pos[0] += player_speed
    Update_e()
    if test_va_cham():
        game_over = True
    draw_ojb()
    frame += 1
    if frame %100 == 0:
        score += 1
    font = pygame.font.SysFont(None, 30)
    text = font.render("Diem: " + str(score), 1, (255,255,255))
    scr.blit(text, (10, 10))
    pygame.display.update()
    clock.tick(100)