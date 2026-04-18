import random
import time
import board
import displayio
import terminalio
import framebufferio
import rgbmatrix
from digitalio import DigitalInOut, Direction, Pull
from analogio import AnalogIn
import adafruit_display_text.label

displayio.release_displays()

# set up the button input
button = DigitalInOut(board.D7)
button.direction = Direction.INPUT
button.pull = Pull.UP

# set up the potentiometer
pot = AnalogIn(board.A5)

#set up the LED display
panel = rgbmatrix.RGBMatrix(
    width=32, bit_depth=4,
    rgb_pins=[board.D8, board.D9, board.D10, board.D11, board.D12, board.D13],
    addr_pins=[board.D4, board.D5, board.D6],
    clock_pin=board.D1, latch_pin=board.D3, output_enable_pin=board.D2)
display = framebufferio.FramebufferDisplay(panel, auto_refresh=False)
SCALE = 1
matrix = displayio.Bitmap(display.width//SCALE, display.height//SCALE, 10)
pixelColor = displayio.Palette(10)
tg1 = displayio.TileGrid(matrix, pixel_shader=pixelColor)
g1 = displayio.Group(scale=SCALE)
g1.append(tg1)
display.root_group = g1

# pallette color index numbers
BLACK, RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE, WHITE, LIME, AQUA = range(10)

# set pallette colors
pixelColor[BLACK] = 0x000000
pixelColor[RED] = 0xff0000
pixelColor[ORANGE] = 0xffa500
pixelColor[YELLOW] = 0xffff00
pixelColor[GREEN] = 0x008000
pixelColor[BLUE] = 0x0000ff
pixelColor[PURPLE] = 0xa020f0
pixelColor[WHITE] = 0xffffff
pixelColor[LIME] = 0x00ff00
pixelColor[AQUA] = 0x00ffff

# ---------------- Utility display functions ----------------

def print_text(inputText: str, value: str | int | None = None) -> None:
    '''
    # call this function with one or two arguments
    # the first argument will print on the top half of the display
    # the second argument (if provided) will print on the bottom half
    '''
    # first line
    topline = adafruit_display_text.label.Label(
        terminalio.FONT,
        color=0xffffff,
        text=inputText
    )
    topline.x = 0
    topline.y = 4

    textGroup = displayio.Group()
    textGroup.append(topline)

    # optional second line
    if value is not None:
        bottomline = adafruit_display_text.label.Label(
            terminalio.FONT,
            color=0xffffff,
            text=str(value)
        )
        bottomline.x = 0
        bottomline.y = 12
        textGroup.append(bottomline)

    display.root_group = textGroup

    display.refresh()

    # display.root_group = g1


def fill_screen(color) -> None:
    # sets each pixel on the display to color
    for i in range(matrix.height * matrix.width):
        matrix[i] = color
    display.refresh()

# ---------------- SPACEINVADERS ----------------
# paste in the space invaders stuff but also rename game to spaceinvadersgame


# ---------------- FLAPPY ----------------
# paste in the flappy bird stuff but also rename game to flappygame 


# ---------------- MENU ----------------
def draw_menu_ui(selected_game: int) -> None:
    fill_screen(BLACK)

#  i just used the functions from each of the games but might need to hardcode it/adjust location but i can't see the board
    invader_pixels = draw_with_rgb

    for px, py in invader_pixels:
        matrix[px + 4, py + 7] = # color
    
    bird_pixels = draw_bird
    for px, py, color in bird_pixels:
        matrix[px + 21, py + 7] = # color

    # ARROW
    matrix[arrow_x, 13] = WHITE
    matrix[arrow_x - 1, 14] = WHITE
    matrix[arrow_x, 14] = WHITE
    matrix[arrow_x + 1, 14] = WHITE
    matrix[arrow_x, 15] = WHITE

    if selected_game == 0:
        arrow_x = 7
    else: 
        arrow_x = 23

def run_menu() -> int:
    print_text("Main Menu") # maybe do a cute name like micro arcade or smth or say welcome idk

    selected_game = 0
    last_selected = -1

    # for this it makes it so if it's over the halfway point then it's flappy bird else it's space invaders, but it might be better to have it change when you turn left vs. right instead of actual potentiometer value but idk how to do that rn
    while button_value == True:
        if pot.value > 31744:
            selected_game = 1
        else:
            selected_game = 0
        
        if selected_game != last_selected:
            draw_menu_ui(selected_game)
            last_selected = selected_game
        
        time.sleep(0.05)
    
    while button.value == False:
        time.sleep(0.05)
    
    g1.remove(menu_label)
    fill_screen(BLACK)

    return selected_game

def main() -> None:
    selection = run_menu()
    if selection == 0:
        game = spaceinvadersgame()
    else:
        game = flappygame

    game.setup_game()
    
    while True:
        game.update(pot.value, not button.value)

main()