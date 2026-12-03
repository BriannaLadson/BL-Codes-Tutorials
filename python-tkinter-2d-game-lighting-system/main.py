from tkinter import *
import random

class Root(Tk):
	def __init__(self):
		super().__init__()
		self.title("Lighting System")
		self.state("zoomed")

		self.tile_map = tile_map = TileMap(self)
		tile_map.pack(fill=BOTH, expand=1)
		
		self.bind("t", tile_map.toggle_torch)
		
		self.bind("<Return>", tile_map.get_random_color)

class TileMap(Canvas):
	def __init__(self, parent):
		super().__init__(
			parent,
			highlightbackground="black",
			highlightthickness=2,
		)

		self.root = parent

		self.map_size = 11

		self.tiles = []
		
		self.torch_active = False
		
		self.light_radius = 4
		
		self.light_color = (255, 255, 255)

		self.bind("<Configure>", self.update_map)

	def update_map(self, event=None):
		self.update_idletasks()

		self.draw_tiles()
		
		self.apply_lighting()

		self.draw_player()

	def draw_tiles(self):
		canvas_width = self.winfo_width()
		canvas_height = self.winfo_height()

		tile_width = canvas_width / self.map_size
		tile_height = canvas_height / self.map_size

		if not self.tiles:
			for sy in range(self.map_size):
				row = []

				for sx in range(self.map_size):
					tx = sx * tile_width
					ty = sy * tile_height

					rect = self.create_rectangle(
						tx, ty,
						tx + tile_width,
						ty + tile_height,
						tags="tile",
						fill="black",
					)

					row.append(rect)

				self.tiles.append(row)

		for sy in range(self.map_size):
			for sx in range(self.map_size):
				rect = self.tiles[sy][sx]

				tx = sx * tile_width
				ty = sy * tile_height

				self.coords(
					rect,
					tx, ty,
					tx + tile_width,
					ty + tile_height,
				)
				
				self.itemconfig(rect, fill="black")

	def draw_player(self):
		tile_width = self.winfo_width() / self.map_size
		tile_height = self.winfo_height() / self.map_size

		center = self.map_size // 2

		cx = (center + 0.5) * tile_width
		cy = (center + 0.5) * tile_height

		font_size = max(1, int(min(tile_width, tile_height) * 0.5))
		font = ("TkDefaultFont", font_size, "bold")

		if not hasattr(self, "player_item"):
			self.player_item = self.create_text(
				cx, cy,
				text="@",
				font=font,
				fill="black"
			)

		else:
			self.coords(self.player_item, cx, cy)
			self.itemconfig(self.player_item, font=font)

		self.tag_raise(self.player_item)

	def toggle_torch(self, event=None):
		self.torch_active = not self.torch_active
		
		self.update_map()
		
	def get_tiles_in_square_radius(self, cx, cy, radius):
		tiles = []
		
		min_x = max(0, cx - radius)
		min_y = max(0, cy - radius)
		
		max_x = min(self.map_size - 1, cx + radius)
		max_y = min(self.map_size - 1, cy + radius)
		
		for sy in range(min_y, max_y + 1):
			for sx in range(min_x, max_x + 1):
				tiles.append((sx, sy))

		return tiles
		
	def get_distance(self, x1, y1, x2, y2):
		dx = x2 - x1
		dy = y2 - y1
		
		return (dx ** 2 + dy ** 2) ** 0.5
		
	def get_tiles_in_circle_radius(self, cx, cy, radius):
		tiles = []
		
		square_tiles = self.get_tiles_in_square_radius(cx, cy, radius)
		
		for sx, sy in square_tiles:
			distance = self.get_distance(cx, cy, sx, sy)
			
			if distance <= radius:
				tiles.append((sx, sy))
				
		return tiles
		
	def apply_lighting(self):
		if not self.torch_active:
			return
			
		center = self.map_size // 2
		
		tiles = self.get_tiles_in_circle_radius(center, center, self.light_radius)
		
		for sx, sy in tiles:
			rect = self.tiles[sy][sx]
			
			distance = self.get_distance(center, center, sx, sy)
			
			brightness = self.get_brightness(distance, self.light_radius)
			
			r = int(self.light_color[0] * brightness)
			g = int(self.light_color[1] * brightness)
			b = int(self.light_color[2] * brightness)
			
			color = f"#{r:02x}{g:02x}{b:02x}"
			
			self.itemconfig(rect, fill=color)

	def get_brightness(self, distance, radius):
		return max(0, 1 - distance / radius)
		
	def get_random_color(self, event=None):
		self.light_color = (
			random.randint(0, 255),
			random.randint(0, 255),
			random.randint(0, 255),
		)
		
		self.update_map()
		
if __name__ == "__main__":
	root = Root()

	root.mainloop()