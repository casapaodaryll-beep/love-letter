import pygame
import asyncio
import webbrowser
import sys

# Initialize Pygame
pygame.init()

# Auto-Detect Screen Resolution for Fullscreen
info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h

# Set Fullscreen Display
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN | pygame.SCALED)
pygame.display.set_caption("Interactive Letter")

# Dynamic Resolution Scale Factor
SCALE = min(WIDTH, HEIGHT) / 420.0

# Fonts scaled to screen resolution
font_body = pygame.font.SysFont("Arial", max(16, int(18 * SCALE)), bold=True)
font_btn = pygame.font.SysFont("Arial", max(14, int(16 * SCALE)), bold=True)

# Colors
BG_COLOR = (18, 10, 26)
CARD_BG = (35, 18, 42)
TEXT_COLOR = (255, 240, 245)
ACCENT_PINK = (255, 105, 180)
GOLD = (255, 215, 0)
LIGHT_PINK = (255, 182, 193)

# Scaled UI Geometry
card_w = int(WIDTH * 0.88)
card_h = int(HEIGHT * 0.50)
card_x = (WIDTH - card_w) // 2
card_y = (HEIGHT - card_h) // 2 - int(20 * SCALE)
card_rect = pygame.Rect(card_x, card_y, card_w, card_h)

btn_w = int(120 * SCALE)
btn_h = int(45 * SCALE)
btn_y = card_y + card_h + int(20 * SCALE)

btn_yes = pygame.Rect(WIDTH // 2 - btn_w - int(10 * SCALE), btn_y, btn_w, btn_h)
btn_no = pygame.Rect(WIDTH // 2 + int(10 * SCALE), btn_y, btn_w, btn_h)

# Target URL
RICKROLL_URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

async def main():
    clock = pygame.time.Clock()
    running = True

    while running:
        # Pygbag async yield required for WebAssembly event loop
        await asyncio.sleep(0)
        
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if btn_yes.collidepoint(event.pos) or btn_no.collidepoint(event.pos):
                    webbrowser.open(RICKROLL_URL)

        # Draw Background
        screen.fill(BG_COLOR)

        # Draw Dynamic Main Card
        pygame.draw.rect(screen, CARD_BG, card_rect, border_radius=int(14 * SCALE))
        pygame.draw.rect(screen, ACCENT_PINK, card_rect, width=int(2 * SCALE), border_radius=int(14 * SCALE))

        # Render Text Inside Card
        text_lines = [
            "My Dearest Friend,",
            "",
            "I built this interactive letter for you.",
            "Would you like to accept my message?"
        ]
        
        y_off = card_rect.y + int(30 * SCALE)
        line_height = int(28 * SCALE)
        for line in text_lines:
            if line:
                txt_surf = font_body.render(line, True, TEXT_COLOR)
                txt_rect = txt_surf.get_rect(center=(WIDTH // 2, y_off))
                screen.blit(txt_surf, txt_rect)
            y_off += line_height

        # Render YES Button
        pygame.draw.rect(screen, ACCENT_PINK, btn_yes, border_radius=int(20 * SCALE))
        pygame.draw.rect(screen, GOLD, btn_yes, width=int(2 * SCALE), border_radius=int(20 * SCALE))
        yes_lbl = font_btn.render("YES ❤", True, TEXT_COLOR)
        screen.blit(yes_lbl, yes_lbl.get_rect(center=btn_yes.center))

        # Render NO Button
        pygame.draw.rect(screen, (70, 35, 55), btn_no, border_radius=int(20 * SCALE))
        pygame.draw.rect(screen, LIGHT_PINK, btn_no, width=int(2 * SCALE), border_radius=int(20 * SCALE))
        no_lbl = font_btn.render("NO 💔", True, TEXT_COLOR)
        screen.blit(no_lbl, no_lbl.get_rect(center=btn_no.center))

        pygame.display.flip()

    pygame.quit()
    sys.exit()

# Run Async Main Engine
asyncio.run(main())
