#!/usr/bin/python3
import random
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class Minesweeper:
    def __init__(self, width=10, height=10, mines=10):
        self.width = width
        self.height = height
        self.mines = set(random.sample(range(width * height), mines))
        self.field = [[' ' for _ in range(width)] for _ in range(height)]
        self.revealed = [[False for _ in range(width)] for _ in range(height)]

    def print_board(self, reveal=False):
        clear_screen()
        print('  ' + ' '.join(str(i) for i in range(self.width)))
        for y in range(self.height):
            print(y, end=' ')
            for x in range(self.width):
                if reveal or self.revealed[y][x]:
                    if (y * self.width + x) in self.mines:
                        print('*', end=' ')
                    else:
                        count = self.count_mines_nearby(x, y)
                        print(count if count > 0 else ' ', end=' ')
                else:
                    print('.', end=' ')
            print()

    def count_mines_nearby(self, x, y):
        count = 0
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if (ny * self.width + nx) in self.mines:
                        count += 1
        return count

    def reveal(self, x, y):
        if (y * self.width + x) in self.mines:
            return False
        self.revealed[y][x] = True
        if self.count_mines_nearby(x, y) == 0:
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < self.width and 0 <= ny < self.height and not self.revealed[ny][nx]:
                        self.reveal(nx, ny)
        return True

    def check_win(self):
        opened = sum(row.count(True) for row in self.revealed)
        return opened == self.width * self.height - len(self.mines)

    def play(self):
        while True:
            self.print_board()
            try:
                x = int(input("Enter x coordinate: "))
                y = int(input("Enter
chmod u+x mines.py
printf '0\n0\n' | python3 -B -c "from mines import Minesweeper; Minesweeper(mines=0).play()"
git add mines.py
git commit -m "Add win detection to mines"
git push -u origin HEAD
cd ~/holbertonschool-chatgpt-introduction/debugging
wget -O mines.py https://raw.githubusercontent.com/hs-hq-service/3156/main/mines.py
cat > /tmp/fix.py << 'EOF'
s = open("mines.py").read()
s = s.replace("    def play(self):", """    def check_win(self):
        opened = sum(row.count(True) for row in self.revealed)
        return opened == self.width * self.height - len(self.mines)

    def play(self):""")
s = s.replace("            except ValueError:", """                if self.check_win():
                    self.print_board()
                    print("Congratulations! You've won the game.")
                    break
            except ValueError:""")
open("mines.py", "w").write(s)
