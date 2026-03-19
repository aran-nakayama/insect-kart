#!/usr/bin/env python3
"""Generate insect sprites for Insect Kart:
  - hero_dragonfly.png (player: トンボ)
  - enemy_kuwagata.png, enemy_tentou.png, enemy_choucho.png,
    enemy_batta.png, enemy_kamakiri.png, enemy_hotaru.png, enemy_dango.png
  - frog.png (obstacle)
"""
from PIL import Image, ImageDraw
import math, os

W, H = 256, 256
OUT = os.path.dirname(os.path.abspath(__file__))


# ── Helper: draw 6 legs ──────────────────────────────────────────────────────
def draw_legs(draw, left_legs, right_legs, color, tip_color=None, width=5):
    tip_color = tip_color or color
    for (bx, by, ex, ey) in left_legs + right_legs:
        draw.line([(bx, by), (ex, ey)], fill=color, width=width)
        draw.ellipse([ex-4, ey-4, ex+4, ey+4], fill=tip_color)

STD_LEFT_LEGS  = [(70,160,30,190),(60,185,20,215),(65,210,35,240)]
STD_RIGHT_LEGS = [(186,160,226,190),(196,185,236,215),(191,210,221,240)]


# ══════════════════════════════════════════════════════════════════════════════
# PLAYER: トンボ (Dragonfly) — rear view
# ══════════════════════════════════════════════════════════════════════════════
def draw_dragonfly(draw):
    # --- Wings (transparent, behind body) ---
    wing_fill = '#B3E5FC'
    wing_outline = '#4FC3F7'
    # Upper wings (large, spread out)
    draw.ellipse([15, 60, 110, 140], fill=wing_fill, outline=wing_outline, width=2)
    draw.ellipse([146, 60, 241, 140], fill=wing_fill, outline=wing_outline, width=2)
    # Wing veins
    for wx in [15, 146]:
        cx = wx + 48
        for angle in [30, 60, 90, 120, 150]:
            rad = math.radians(angle)
            draw.line([(cx, 100), (cx + math.cos(rad)*42, 100 - math.sin(rad)*35)],
                      fill=wing_outline, width=1)
    # Lower wings (smaller)
    draw.ellipse([30, 130, 105, 195], fill=wing_fill, outline=wing_outline, width=2)
    draw.ellipse([151, 130, 226, 195], fill=wing_fill, outline=wing_outline, width=2)

    # --- Abdomen (long, slender tail) ---
    for i in range(8):
        y = 140 + i * 14
        r = 18 - i * 1.5
        draw.ellipse([128-r, y, 128+r, y+16], fill='#1565C0')
        draw.ellipse([128-r+3, y+2, 128+r-3, y+12], fill='#1976D2')

    # --- Thorax ---
    draw.ellipse([100, 85, 156, 145], fill='#0D47A1')
    draw.ellipse([108, 92, 148, 138], fill='#1565C0')

    # --- Head ---
    draw.ellipse([90, 40, 166, 95], fill='#0D47A1')
    # Big compound eyes
    for ex in [78, 148]:
        draw.ellipse([ex, 38, ex+30, 78], fill='#E1F5FE', outline='#0D47A1', width=2)
        draw.ellipse([ex+6, 44, ex+24, 72], fill='#4FC3F7')
        draw.ellipse([ex+10, 48, ex+20, 62], fill='#0288D1')
        draw.ellipse([ex+12, 50, ex+17, 56], fill='#FFFFFF')

    # --- 6 tiny legs ---
    leg_c = '#0D47A1'
    for (bx, by, ex, ey) in [(105,130,80,160),(100,140,70,175),(105,148,80,185),
                              (151,130,176,160),(156,140,186,175),(151,148,176,185)]:
        draw.line([(bx,by),(ex,ey)], fill=leg_c, width=3)


# ══════════════════════════════════════════════════════════════════════════════
# ENEMY 1: クワガタ (Stag Beetle)
# ══════════════════════════════════════════════════════════════════════════════
def draw_kuwagata(draw):
    draw_legs(draw, STD_LEFT_LEGS, STD_RIGHT_LEGS, '#1a1a1a', '#0a0a0a')
    draw.ellipse([55,90,201,250], fill='#2a1a0a')
    draw.ellipse([75,100,181,230], fill='#3a2a1a')
    draw.line([(128,95),(128,245)], fill='#1a0a00', width=3)
    draw.ellipse([85,110,120,155], fill='#4a3a2a')
    draw.ellipse([60,60,196,120], fill='#1a0a00')
    draw.ellipse([75,68,181,112], fill='#2a1a0a')
    # Mandibles
    draw.line([(95,55),(55,10)], fill='#2a1a0a', width=6)
    draw.line([(55,10),(75,25)], fill='#2a1a0a', width=4)
    draw.line([(161,55),(201,10)], fill='#2a1a0a', width=6)
    draw.line([(201,10),(181,25)], fill='#2a1a0a', width=4)
    draw.ellipse([95,40,161,80], fill='#1a0a00')
    draw.line([(110,48),(90,28)], fill='#1a0a00', width=3)
    draw.line([(146,48),(166,28)], fill='#1a0a00', width=3)


# ══════════════════════════════════════════════════════════════════════════════
# ENEMY 2: テントウムシ (Ladybug)
# ══════════════════════════════════════════════════════════════════════════════
def draw_tentou(draw):
    draw_legs(draw, STD_LEFT_LEGS, STD_RIGHT_LEGS, '#1a1a1a', '#0a0a0a')
    # Body - red with black spots
    draw.ellipse([50,85,206,250], fill='#D32F2F')
    draw.ellipse([65,95,191,240], fill='#E53935')
    draw.line([(128,90),(128,248)], fill='#1a1a1a', width=3)
    # Spots
    for (sx,sy,sr) in [(90,130,14),(165,125,12),(85,180,13),(170,175,11),(105,220,10),(155,218,11)]:
        draw.ellipse([sx-sr,sy-sr,sx+sr,sy+sr], fill='#1a1a1a')
    # Pronotum (black)
    draw.ellipse([65,55,191,115], fill='#1a1a1a')
    # Head
    draw.ellipse([100,35,156,75], fill='#1a1a1a')
    draw.line([(112,40),(95,15)], fill='#1a1a1a', width=3)
    draw.line([(144,40),(161,15)], fill='#1a1a1a', width=3)
    draw.ellipse([88,8,102,22], fill='#1a1a1a')
    draw.ellipse([154,8,168,22], fill='#1a1a1a')
    # Eyes
    for ex in [100,142]:
        draw.ellipse([ex,42,ex+14,56], fill='#FFFFFF')
        draw.ellipse([ex+4,46,ex+10,52], fill='#1a1a1a')


# ══════════════════════════════════════════════════════════════════════════════
# ENEMY 3: チョウチョ (Butterfly)
# ══════════════════════════════════════════════════════════════════════════════
def draw_choucho(draw):
    # Wings
    wing_colors = [('#FF8F00','#FFB300'), ('#E65100','#FF6D00')]
    # Upper wings
    draw.ellipse([10,50,118,160], fill='#FF8F00', outline='#E65100', width=2)
    draw.ellipse([138,50,246,160], fill='#FF8F00', outline='#E65100', width=2)
    # Wing patterns
    draw.ellipse([30,70,98,140], fill='#FFB300')
    draw.ellipse([158,70,226,140], fill='#FFB300')
    draw.ellipse([45,85,83,125], fill='#FFF8E1')
    draw.ellipse([173,85,211,125], fill='#FFF8E1')
    # Lower wings
    draw.ellipse([25,140,110,210], fill='#FF6D00', outline='#E65100', width=2)
    draw.ellipse([146,140,231,210], fill='#FF6D00', outline='#E65100', width=2)
    draw.ellipse([40,150,95,200], fill='#FFB300')
    draw.ellipse([161,150,216,200], fill='#FFB300')
    # Body
    for i in range(6):
        y = 90 + i * 22
        draw.ellipse([118,y,138,y+24], fill='#3E2723')
    # Head
    draw.ellipse([110,55,146,90], fill='#3E2723')
    # Antennae (curly)
    draw.line([(118,60),(100,25)], fill='#3E2723', width=2)
    draw.line([(100,25),(90,20)], fill='#3E2723', width=2)
    draw.line([(138,60),(156,25)], fill='#3E2723', width=2)
    draw.line([(156,25),(166,20)], fill='#3E2723', width=2)
    draw.ellipse([85,15,95,25], fill='#FF8F00')
    draw.ellipse([161,15,171,25], fill='#FF8F00')
    # Eyes
    for ex in [112,136]:
        draw.ellipse([ex,62,ex+10,72], fill='#FFFFFF')
        draw.ellipse([ex+3,65,ex+7,69], fill='#1a1a1a')


# ══════════════════════════════════════════════════════════════════════════════
# ENEMY 4: バッタ (Grasshopper)
# ══════════════════════════════════════════════════════════════════════════════
def draw_batta(draw):
    # Hind legs (large, bent)
    leg_c = '#33691E'
    draw.line([(65,150),(30,120)], fill=leg_c, width=6)
    draw.line([(30,120),(15,180)], fill=leg_c, width=5)
    draw.line([(15,180),(30,240)], fill=leg_c, width=4)
    draw.line([(191,150),(226,120)], fill=leg_c, width=6)
    draw.line([(226,120),(241,180)], fill=leg_c, width=5)
    draw.line([(241,180),(226,240)], fill=leg_c, width=4)
    # Mid/front legs
    for (bx,by,ex,ey) in [(75,175,50,210),(80,195,55,235),(181,175,206,210),(176,195,201,235)]:
        draw.line([(bx,by),(ex,ey)], fill=leg_c, width=4)
    # Body
    draw.ellipse([65,80,191,250], fill='#558B2F')
    draw.ellipse([78,90,178,240], fill='#689F38')
    # Pronotum
    draw.ellipse([70,55,186,115], fill='#33691E')
    draw.ellipse([82,62,174,108], fill='#558B2F')
    # Head
    draw.ellipse([90,30,166,80], fill='#33691E')
    draw.ellipse([98,38,158,72], fill='#558B2F')
    # Eyes
    for ex in [85,150]:
        draw.ellipse([ex,32,ex+22,55], fill='#C5E1A5')
        draw.ellipse([ex+5,38,ex+17,50], fill='#33691E')
        draw.ellipse([ex+8,41,ex+14,47], fill='#1a1a1a')
    # Antennae
    draw.line([(108,35),(85,5)], fill='#33691E', width=2)
    draw.line([(148,35),(171,5)], fill='#33691E', width=2)


# ══════════════════════════════════════════════════════════════════════════════
# ENEMY 5: カマキリ (Mantis)
# ══════════════════════════════════════════════════════════════════════════════
def draw_kamakiri(draw):
    # Raptorial forelegs (raised)
    arm_c = '#2E7D32'
    # Left arm
    draw.line([(85,100),(50,60)], fill=arm_c, width=5)
    draw.line([(50,60),(35,90)], fill=arm_c, width=4)
    draw.line([(35,90),(30,70)], fill='#1B5E20', width=3)  # spike
    # Right arm
    draw.line([(171,100),(206,60)], fill=arm_c, width=5)
    draw.line([(206,60),(221,90)], fill=arm_c, width=4)
    draw.line([(221,90),(226,70)], fill='#1B5E20', width=3)
    # Mid/hind legs
    for (bx,by,ex,ey) in [(75,170,40,200),(70,195,35,235),
                           (181,170,216,200),(186,195,221,235)]:
        draw.line([(bx,by),(ex,ey)], fill=arm_c, width=4)
    # Abdomen (long)
    for i in range(5):
        y = 145 + i * 20
        r = 28 - i * 2
        draw.ellipse([128-r,y,128+r,y+24], fill='#4CAF50')
    # Thorax
    draw.ellipse([90,85,166,155], fill='#2E7D32')
    draw.ellipse([100,92,156,148], fill='#388E3C')
    # Head (triangular feel)
    draw.polygon([(128,30),(90,70),(166,70)], fill='#2E7D32')
    draw.polygon([(128,38),(100,65),(156,65)], fill='#388E3C')
    # Eyes
    for ex in [85,150]:
        draw.ellipse([ex,35,ex+22,58], fill='#C8E6C9')
        draw.ellipse([ex+5,40,ex+17,53], fill='#1B5E20')
        draw.ellipse([ex+8,43,ex+14,50], fill='#1a1a1a')
    # Antennae
    draw.line([(110,35),(90,8)], fill='#2E7D32', width=2)
    draw.line([(146,35),(166,8)], fill='#2E7D32', width=2)


# ══════════════════════════════════════════════════════════════════════════════
# ENEMY 6: ホタル (Firefly)
# ══════════════════════════════════════════════════════════════════════════════
def draw_hotaru(draw):
    draw_legs(draw, STD_LEFT_LEGS, STD_RIGHT_LEGS, '#4E342E', '#3E2723')
    # Body
    draw.ellipse([55,90,201,250], fill='#4E342E')
    draw.ellipse([72,100,184,240], fill='#5D4037')
    draw.line([(128,95),(128,245)], fill='#3E2723', width=2)
    # Glowing abdomen tip
    draw.ellipse([85,200,171,252], fill='#FFFF00')
    draw.ellipse([95,210,161,248], fill='#FFEB3B')
    draw.ellipse([105,218,151,245], fill='#FFF9C4')
    # Pronotum (reddish edge)
    draw.ellipse([60,55,196,115], fill='#8D6E63')
    draw.ellipse([72,62,184,108], fill='#A1887F')
    # Red edge marking
    draw.arc([60,55,196,115], start=200, end=340, fill='#E53935', width=3)
    # Head
    draw.ellipse([95,35,161,75], fill='#4E342E')
    # Eyes
    for ex in [92,148]:
        draw.ellipse([ex,38,ex+18,56], fill='#FFFFFF')
        draw.ellipse([ex+4,42,ex+14,52], fill='#4E342E')
        draw.ellipse([ex+6,44,ex+12,50], fill='#1a1a1a')
    # Antennae
    draw.line([(110,40),(92,15)], fill='#4E342E', width=2)
    draw.line([(146,40),(164,15)], fill='#4E342E', width=2)


# ══════════════════════════════════════════════════════════════════════════════
# ENEMY 7: ダンゴムシ (Pill Bug / Roly Poly)
# ══════════════════════════════════════════════════════════════════════════════
def draw_dango(draw):
    # Many tiny legs
    leg_c = '#455A64'
    for i in range(7):
        y = 115 + i * 18
        draw.line([(72,y),(40,y+15)], fill=leg_c, width=3)
        draw.line([(184,y),(216,y+15)], fill=leg_c, width=3)
    # Body segments (armored, rounded)
    for i in range(7):
        y = 75 + i * 25
        shade = 96 + i * 5
        c = f'#{shade:02x}{shade:02x}{shade+10:02x}'
        draw.ellipse([50, y, 206, y+30], fill=c)
    # Outer shell
    draw.ellipse([48,73,208,252], fill=None, outline='#37474F', width=3)
    # Head
    draw.ellipse([85,40,171,90], fill='#546E7A')
    draw.ellipse([95,48,161,82], fill='#607D8B')
    # Antennae
    draw.line([(105,48),(88,22)], fill='#455A64', width=3)
    draw.line([(151,48),(168,22)], fill='#455A64', width=3)
    # Eyes
    for ex in [95,145]:
        draw.ellipse([ex,50,ex+16,66], fill='#ECEFF1')
        draw.ellipse([ex+4,54,ex+12,62], fill='#263238')


# ══════════════════════════════════════════════════════════════════════════════
# OBSTACLE: カエル (Frog)
# ══════════════════════════════════════════════════════════════════════════════
def draw_frog(draw):
    # Body
    draw.ellipse([50,100,206,240], fill='#4CAF50')
    draw.ellipse([65,110,191,230], fill='#66BB6A')
    draw.ellipse([85,150,171,235], fill='#A5D6A7')
    # Back legs
    draw.ellipse([20,180,80,230], fill='#4CAF50')
    draw.ellipse([10,210,55,250], fill='#388E3C')
    for tx in [15,28,41]:
        draw.ellipse([tx,238,tx+10,252], fill='#2E7D32')
    draw.ellipse([176,180,236,230], fill='#4CAF50')
    draw.ellipse([201,210,246,250], fill='#388E3C')
    for tx in [205,218,231]:
        draw.ellipse([tx,238,tx+10,252], fill='#2E7D32')
    # Front legs
    draw.rectangle([60,210,78,245], fill='#4CAF50')
    draw.ellipse([52,235,82,252], fill='#388E3C')
    draw.rectangle([178,210,196,245], fill='#4CAF50')
    draw.ellipse([174,235,204,252], fill='#388E3C')
    # Eyes
    for ex in [68,148]:
        draw.ellipse([ex,60,ex+40,110], fill='#4CAF50')
        draw.ellipse([ex+5,65,ex+35,105], fill='#FFFFFF')
        draw.ellipse([ex+10,72,ex+30,98], fill='#1B5E20')
        draw.ellipse([ex+15,78,ex+25,92], fill='#0a0a0a')
        draw.ellipse([ex+12,73,ex+18,80], fill='#FFFFFF')
    # Mouth
    draw.arc([80,160,176,210], start=0, end=180, fill='#2E7D32', width=3)
    # Spots
    for (sx,sy,sr) in [(100,120,12),(150,130,10),(120,145,8),(160,155,9)]:
        draw.ellipse([sx-sr,sy-sr,sx+sr,sy+sr], fill='#388E3C')
    # Leaf hat
    draw.polygon([(128,40),(90,70),(100,68),(128,50),(156,68),(166,70)], fill='#2E7D32')
    draw.line([(128,42),(128,65)], fill='#1B5E20', width=2)
    draw.line([(128,55),(110,65)], fill='#1B5E20', width=1)
    draw.line([(128,55),(146,65)], fill='#1B5E20', width=1)


# ══════════════════════════════════════════════════════════════════════════════
# Generate all images
# ══════════════════════════════════════════════════════════════════════════════
SPRITES = [
    ('hero_dragonfly.png', draw_dragonfly),
    ('enemy_kuwagata.png', draw_kuwagata),
    ('enemy_tentou.png',   draw_tentou),
    ('enemy_choucho.png',  draw_choucho),
    ('enemy_batta.png',    draw_batta),
    ('enemy_kamakiri.png', draw_kamakiri),
    ('enemy_hotaru.png',   draw_hotaru),
    ('enemy_dango.png',    draw_dango),
    ('frog.png',           draw_frog),
]

for fname, draw_fn in SPRITES:
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(img))
    img.save(os.path.join(OUT, fname))
    print(f"✓ {fname}")

print("Done!")
