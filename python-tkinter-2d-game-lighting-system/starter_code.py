from tkinter import *

class Root(Tk):
	def __init__(self):
		super().__init__()
		self.title("Lighting System")
		self.state("zoomed")

		self.tile_map = tile_map = TileMap(self)
		tile_map.pack(fill=BOTH, expand=1)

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

		self.bind("<Configure>", self.update_map)

	def update_map(self, event=None):
		self.update_idletasks()

		self.draw_tiles()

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
				fill="white"
			)

		else:
			self.coords(self.player_item, cx, cy)
			self.itemconfig(self.player_item, font=font)

		self.tag_raise(self.player_item)

if __name__ == "__main__":
	root = Root()

	root.mainloop()