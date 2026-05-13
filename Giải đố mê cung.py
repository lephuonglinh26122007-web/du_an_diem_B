import pygame # Truy cập thư viện Pygame để tạo game
import sys # Thư viện sys để thoát chương trình an toàn

pygame.init() # Khởi tạo Pygame, bắt buộc phải gọi trước khi sử dụng bất kỳ tính năng nào của Pygame

screen_size = (750, 750) # Kích thước cửa sổ game
screen = pygame.display.set_mode(screen_size) # Tạo cửa sổ game với kích thước đã định nghĩa
#Load ảnh, chỉnh thông số nếu cần
background = pygame.image.load("F:\Linh Python VSCode\PYGAME\GAME MÊ CUNG\IMG\zombie.jpg")
background_img = pygame.transform.scale(background, screen_size)
text = pygame.image.load("F:\Linh Python VSCode\PYGAME\GAME MÊ CUNG\IMG\Text.png")
text_img= pygame.transform.scale(text, (640, 480))
character = pygame.image.load("F:\Linh Python VSCode\PYGAME\GAME MÊ CUNG\IMG\character.png")
goal = pygame.image.load("F:\Linh Python VSCode\PYGAME\GAME MÊ CUNG\IMG\goal.png")

# Bản đồ mê cung: 1 = Tường, 0 = Đường đi, 2 = Đích đến
lv1 = [
    [1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,1,1,1],
    [1,0,1,0,0,0,1,0,0,0,1],
    [1,0,1,1,1,0,1,0,1,0,1],
    [1,0,0,0,1,0,0,0,1,0,1],
    [1,0,1,0,1,1,1,1,1,0,1],
    [1,0,1,0,0,0,0,0,1,0,1],
    [1,1,1,1,1,1,1,1,1,0,1],
    [1,2,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1],
]

lv2 = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,1,0,0,1,0,0,0,0,1],
    [1,0,1,1,1,0,1,0,1,1,1,1,1,0,1],
    [1,0,1,0,0,0,1,0,1,0,0,0,1,0,1],
    [1,0,1,1,1,1,1,0,1,0,1,0,1,0,1],
    [1,0,1,0,0,0,0,0,1,0,1,0,0,0,1],
    [1,0,1,1,1,1,1,1,1,0,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,1,0,0,0,1],
    [1,1,1,1,1,1,1,0,1,1,1,0,1,0,1],
    [1,0,0,0,1,0,0,0,0,0,0,0,1,0,1],
    [1,0,1,0,1,1,1,1,1,1,1,1,1,0,1],
    [1,0,1,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,2,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

lv3 = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1], #1
    [1,0,1,0,0,0,1,1,1,0,0,0,0,0,0,0,1,0,0,1,1], #2
    [1,0,1,0,1,0,1,0,0,0,1,0,1,1,1,0,1,0,1,1,1], #3
    [1,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1], #4
    [1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,1,1,0,1,0,1], #5
    [1,0,0,0,1,0,0,0,1,0,1,1,1,0,1,0,0,0,1,0,1], #6
    [1,1,1,1,1,1,1,1,1,0,1,0,1,0,0,0,1,1,1,0,1], #7
    [1,0,0,0,1,0,0,0,0,0,0,0,1,1,1,0,1,0,0,0,1], #8
    [1,0,1,0,1,1,1,1,1,1,1,0,0,0,1,0,1,0,1,0,1], #9
    [1,0,1,0,1,0,0,0,0,1,1,1,1,0,1,0,0,0,1,0,1], #10
    [1,0,1,0,0,0,1,1,1,1,2,1,0,0,1,1,1,1,1,0,1], #11
    [1,0,1,0,1,0,1,0,0,0,0,1,1,1,1,0,0,0,1,0,1], #12
    [1,0,1,1,1,0,1,0,1,1,1,1,1,1,1,1,1,0,1,0,1], #13
    [1,0,0,1,0,0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,1], #14
    [1,1,0,1,0,1,1,0,1,1,1,1,1,1,1,0,1,0,1,0,1], #15
    [1,1,0,1,0,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1], #16
    [1,0,0,1,1,1,1,1,1,0,1,1,1,0,1,0,1,1,0,1,1], #17
    [1,0,1,1,1,1,1,0,0,0,1,0,0,0,1,0,0,0,0,0,1], #18
    [1,0,1,0,0,0,1,0,1,0,1,1,1,1,1,1,1,1,1,0,1], #19
    [1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1], #20
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1], #21
]
levels = [lv1, lv2, lv3]

current_level = 0 # Biến toàn cục để theo dõi level hiện tại, bắt đầu từ 0 (lv1)
maze = levels[current_level] # Lấy bản đồ mê cung của level hiện tại

pygame.display.set_caption("Game Mê Cung")
clock = pygame.time.Clock()

def load_level(): # Hàm để tải level mới, cập nhật các biến toàn cục liên quan đến bản đồ và nhân vật
    global maze, tile_size, player_pos, rows, cols # Sử dụng global để sửa đổi các biến toàn cục trong hàm
    maze = levels[current_level] # Cập nhật bản đồ mê cung theo level hiện tại

    # Lấy số hàng và số cột của màn hiện tại
    rows = len(maze) # Số hàng = độ dài của mảng maze
    cols = len(maze[0]) # Số cột = độ dài của hàng đầu tiên (giả sử tất cả hàng có cùng số cột)
    
    # Tính TILE_SIZE sao cho vừa khít SCREEN_SIZE
    # Chúng ta lấy SCREEN_SIZE chia cho số lượng ô lớn nhất (hàng hoặc cột)
    tile_size = screen_size[0] // max(rows, cols) # Kích thước mỗi ô vuông, đảm bảo vừa khít
    
    # Reset vị trí nhân vật
    player_pos = [1, 1]


# Tải level ban đầu trước khi bắt đầu vòng lặp
load_level()

# --- 2. ĐỊNH NGHĨA MÀU SẮC (RGB) ---
white = (240, 240, 240) # Đường đi
black = (50, 50, 50)    # Tường
red = (255, 100, 100)   # Nhân vật
green = (50, 200, 50)   # Đích đến

# --- 3. QUẢN LÝ NHÂN VẬT ---
# Vị trí xuất phát ban đầu: Hàng 1, Cột 1

def move_player(dx, dy):
    """Tính toán vị trí mới và kiểm tra xem có đâm vào tường không"""
    new_row = player_pos[0] + dy # Hàng mới = Hàng hiện tại + dy (dy là sự thay đổi hàng, ví dụ: -1 cho lên, +1 cho xuống)
    new_col = player_pos[1] + dx # Cột mới = Cột hiện tại + dx (dx là sự thay đổi cột, ví dụ: -1 cho trái, +1 cho phải)

    # Kiểm tra biên để tránh lỗi IndexError
    if new_row < 0 or new_row >= rows or new_col < 0 or new_col >= cols: # Nếu vị trí mới vượt ra ngoài biên của bản đồ
        return
    
    # CHÌA KHÓA: Chỉ cho phép đi nếu ô phía trước KHÔNG PHẢI là tường (khác 1)
    if maze[new_row][new_col] != 1:
        player_pos[0] = new_row
        player_pos[1] = new_col

def draw_maze():
    """Duyệt qua mảng maze để vẽ các ô gạch lên màn hình"""
    for row in range(rows):
        for col in range(cols):
            x = col * tile_size # Tọa độ pixel = Cột * Kích thước ô
            y = row * tile_size # Tọa độ pixel = Hàng * Kích thước ô
            # Kiểm tra giá trị trong mảng để vẽ màu tương ứng
            if maze[row][col] == 1:
                pygame.draw.rect(screen, black, (x, y, tile_size, tile_size))
            elif maze[row][col] == 0:
                pygame.draw.rect(screen, white, (x, y, tile_size, tile_size))
            elif maze[row][col] == 2:
                pygame.draw.rect(screen, green, (x, y, tile_size, tile_size))
                goal_img = pygame.transform.scale(goal, (tile_size, tile_size)) 
                screen.blit(goal_img, (x, y, tile_size, tile_size)) # Vẽ ảnh đích đến, căn giữa ô

            # Vẽ viền kẻ lưới nhạt màu cho đẹp và dễ nhìn
            pygame.draw.rect(screen, (102,33,11), (x, y, tile_size, tile_size), 1)

# --- 4. VÒNG LẶP TRÒ CHƠI (GAME LOOP) ---
running = True
won = False

while running:
    # Giới hạn tốc độ khung hình (30 FPS)
    clock.tick(30)
    
    # Lắng nghe các sự kiện từ người chơi
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        # Xử lý phím mũi tên (chỉ cho di chuyển nếu chưa thắng)
        if event.type == pygame.KEYDOWN and not won: # Nếu có phím được nhấn và chưa thắng
            if event.key == pygame.K_UP:    move_player(0, -1)
            if event.key == pygame.K_DOWN:  move_player(0, 1)
            if event.key == pygame.K_LEFT:  move_player(-1, 0)
            if event.key == pygame.K_RIGHT: move_player(1, 0)

    # Làm sạch màn hình mỗi khung hình
    screen.fill(white)

    draw_maze()
        
    # 2. Vẽ nhân vật (Hình tròn màu hồng đỏ)
    # Tọa độ pixel = Vị trí cột/hàng * Kích thước ô + Phân nửa ô (để nằm giữa)
    char_x = player_pos[1] * tile_size + tile_size // 2 # Cột * Kích thước ô + Phân nửa ô để căn giữa
    char_y = player_pos[0] * tile_size + tile_size // 2 # Hàng * Kích thước ô + Phân nửa ô để căn giữa
    '''pygame.draw.circle(screen, red, (char_x, char_y), int(tile_size * 0.4))'''

    character_img = pygame.transform.scale(character, (tile_size, tile_size))
    screen.blit(character_img, (char_x - tile_size // 2, char_y - tile_size // 2)) # Vẽ ảnh nhân vật, trừ đi phân nửa kích thước ô để căn giữa

# 3. Kiểm tra chạm đích (số 2)
    if maze[player_pos[0]][player_pos[1]] == 2:
        # Tăng level lên 1
        current_level += 1
        
        # Nếu vẫn còn level để chơi
        if current_level < len(levels):
            load_level() # Tải màn mới
        else:
            # Nếu đã hết level (phá đảo)
            won = True
            '''screen.fill((240, 240, 240)) #FILL MÀU MÀN HÌNH'''
            screen.blit(background_img, (0, 0)) # Vẽ ảnh nền từ tọa độ (0,0)
            font = pygame.font.SysFont(None, 80) # Tạo font chữ mặc định với kích thước 80
            text_surface = font.render("YOU WIN!", True, green) # Tạo bề mặt chữ "YOU WIN!" với màu xanh lá cây
            
            # Tính lại WIDTH, HEIGHT dựa trên màn cuối cùng để căn giữa chữ
            ''' WIDTH = len(maze[0]) * tile_size # Số cột * Kích thước ô
            HEIGHT = len(maze) * tile_size # Số hàng * Kích thước ô
            text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2)) # Lấy hình chữ nhật của text_surface và căn giữa nó trong màn hình
            screen.blit(text_surface, text_rect) # Vẽ bề mặt chữ lên'''

            screen.blit(text_img, (-15,85)) # Vẽ ảnh chữ "YOU WIN!" lên từ góc trên bên trái (0,0)
    # 4. Đẩy bản vẽ ra màn hình
    pygame.display.flip()

# Kết thúc an toàn
pygame.quit()
sys.exit()