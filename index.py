import requests
import pygame
import time
import random

pygame.font.init()


pygame.mixer.init()

pygame.mixer.music.load("f1sound.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

WIDTH, HEIGHT = 1000, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("F1")

BG = pygame.transform.scale(
    pygame.image.load("achtergrond.jpg"),
    (WIDTH, HEIGHT)
)


PLAYER_WIDTH = 50
PLAYER_HEIGHT = 80
PLAYER_VEL = 5

CAR_WIDTH = 50
CAR_HEIGHT = 80
CAR_VEL = 3

CAR_IMAGE = pygame.image.load(
    "f1.webp"
).convert_alpha()

CAR_IMAGE = pygame.transform.scale(
    CAR_IMAGE,
    (CAR_WIDTH, CAR_HEIGHT)
)

PERSON_WIDTH = 100
PERSON_HEIGHT = 120
PERSON_VEL = 4

PERSON_IMAGE = pygame.image.load(
    "thegoat.webp"
).convert_alpha()

PERSON_IMAGE = pygame.transform.scale(
    PERSON_IMAGE,
    (PERSON_WIDTH, PERSON_HEIGHT)
)

FONT = pygame.font.SysFont("comicsans", 30)


def explosion(x, y):

    explosion_sound.play()

    particles = []

    for _ in range(40):

        particles.append({
            "x": x,
            "y": y,
            "dx": random.uniform(-6, 6),
            "dy": random.uniform(-6, 6),
            "size": random.randint(4, 10),
            "life": random.randint(20, 40)
        })
    for _ in range(40):

        WIN.blit(BG, (0, 0))

        for particle in particles:

            pygame.draw.circle(
                WIN,
                (
                    int(particle["x"]),
                    int(particle["y"])
                ),
                particle["size"]
            )

            particle["x"] += particle["dx"]
            particle["y"] += particle["dy"]

            particle["dy"] += 0.2

            particle["life"] -= 1

            particle["size"] = max(
                1,
                particle["size"] - 0.2
            )

        pygame.display.update()
        pygame.time.delay(25)
def draw(player, person, elapsed_time, cars):

    WIN.blit(BG, (0, 0))

    time_text = FONT.render(
        f"Time: {round(elapsed_time)}s",
        1,
        "white"
    )

    WIN.blit(
        time_text,
        (10, 10)
    )

    WIN.blit(
        PERSON_IMAGE,
        (person.x, person.y)
    )

    pygame.draw.rect(
        WIN,
        "red",
        player
    )

    for car in cars:

        WIN.blit(
            CAR_IMAGE,
            (car.x, car.y)
        )

    pygame.display.update()



def main():

    run = True

    
    player = pygame.Rect(
        200,
        HEIGHT - PLAYER_HEIGHT,
        PLAYER_WIDTH,
        PLAYER_HEIGHT
    )

    person = pygame.Rect(
        WIDTH // 2 - PERSON_WIDTH // 2,
        20,
        PERSON_WIDTH,
        PERSON_HEIGHT
    )

    person_direction = 1


    clock = pygame.time.Clock()

    start_time = time.time()
    elapsed_time = 0

   
    player_name = "Speler1"


    car_add_increment = 1500
    car_count = 0

    cars = []

    hit = False


    while run:

        delta_time = clock.tick(60)

        car_count += delta_time

        elapsed_time = time.time() - start_time

       

        person.x += PERSON_VEL * person_direction

        if person.x + PERSON_WIDTH >= WIDTH:

            person.x = WIDTH - PERSON_WIDTH

            person_direction = -1

        if person.x <= 0:

            person.x = 0

            person_direction = 1

       
        if car_count > car_add_increment:

            car_x = person.centerx - CAR_WIDTH // 2

            car = pygame.Rect(
                car_x,
                person.bottom,
                CAR_WIDTH,
                CAR_HEIGHT
            )

            cars.append(car)

            car_count = 0

            car_add_increment = max(
                300,
                car_add_increment - 30
            )

      

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                run = False
                break


        keys = pygame.key.get_pressed()

        if (
            keys[pygame.K_LEFT]
            and player.x - PLAYER_VEL >= 0
        ):

            player.x -= PLAYER_VEL

        if (
            keys[pygame.K_RIGHT]
            and player.x + PLAYER_VEL + player.width <= WIDTH
        ):

            player.x += PLAYER_VEL


        for car in cars[:]:

            car.y += CAR_VEL

            if car.y > HEIGHT:

                cars.remove(car)

            elif car.colliderect(player):

                cars.remove(car)

                explosion(
                    player.centerx,
                    player.centery
                )

                hit = True

                break

       
        if hit:
            lost_text = FONT.render(
                "You Lost!",
                1,
                "white"
            )

            WIN.blit(
                lost_text,
                (
                    WIDTH / 2
                    - lost_text.get_width() / 2,
                    HEIGHT / 2
                    - lost_text.get_height() / 2
                )
            )

            pygame.display.update()

            pygame.time.delay(4000)

            break


        draw(
            player,
            person,
            elapsed_time,
            cars
        )

    pygame.quit()

if __name__ == "__main__":
    main()