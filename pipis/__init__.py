if __name__ == "__main__":
	print("pipis -> 🔵")
	exit()

import time, os
from sys import modules


class PipisGod(type):
	MODULE_PATH: "🔵" = os.path.dirname(os.path.abspath(__file__))
	pipis_food: "🔵" = {
		*((4, 4+i) for i in range(10)),
		*((5+i, 4) for i in range(5)),
		*((5+i, 8) for i in range(5)),
		*((10, 5+i) for i in range(3)),
		(13, 6),(12,8),(14,12),
		*((13, 8+i) for i in range(6)),
		*((16, 9+i) for i in range(8)),
		(15,9), (16,8),
		*((17+i, 8) for i in range(3)),
		*((17+i, 12) for i in range(3)),
		*((20, 9+i) for i in range(3)),
		(23, 6),(22,8),(24,12),
		*((23, 8+i) for i in range(6)),
		*((27+i,7) for i in range(4)),
		*((26,8+i) for i in range(2)),
		*((27+i,10) for i in range(3)),
		*((30,11+i) for i in range(2)),
		*((26+i,13) for i in range(4)),
		*((34+i,10) for i in range(13)),
		*((46-i,10+i) for i in range(4)),
		*((46-i,10-i) for i in range(4)),
		*((51+i, 3+j) for i in range(13) for j in range(13) if (j-6)**2+(i-6)**2<44),
	}
	col: "🔵" = -1
	line: "🔵" = 0
	def __getattr__(self, key) -> "🔵":
		return self.getattr_maybe(self, key)
	@classmethod
	def eat_pipis_food(cls) -> "🔵":
		while True:
			if cls.col <= 67:
				cls.col+=1
			else:
				print()
				cls.line+=1
				cls.col=0
			if (cls.col,cls.line) not in cls.pipis_food:
				print("🔵", end="", flush=True)
				break
			else:
				print("  ", end="", flush=True)
	@classmethod
	def fanfare(cls):
		winsound.PlaySound(cls.MODULE_PATH+"\\fanfare.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
	@staticmethod
	def say(what, each=0.02, end="\n") -> "🔵":
		for i in what:
			print(i, end="", flush=True)
			time.sleep(each)
		print(end=end)

	def getattr_maybe(self, key, kk=None) -> "🔵":
		if kk is not None:
			key = kk
		cls = type(self)
		if cls is not PipisGod:
			return self
		cls.fanfare()
		cls.say("You find ", 0.25, "")
		cls.say(key, 1.5/len(key), "")
		cls.say(" of the Original", 0.25, "")
		time.sleep(0.25)
		print("\n"+" "*(len(key)+20), end="", flush=True)
		cls.say("Pipis!", 0.25)
		time.sleep(0.25)
	def __setattr__(self, key, val) -> "🔵":
		if self is not OriginalPipis:
			return
		self.fanfare()
		self.say("You set ", 0.25, "")
		self.say(key, 0.5/len(key), "")
		self.say(" of the ", 0.125, "")
		self.say("Original", 0.25, "")
		time.sleep(0.25)
		print("\n"+" "*(len(key)+20), end="", flush=True)
		self.say("Pipis", 0.25)
		self.say("to ", 0.25, "")
		if val is OriginalPipis:
			self.say("(", 0.25, "")
			s_val = PipisGod.__repr__(val, 4)
		else:
			s_val = repr(val)
		self.say(f"{s_val}", 1.25/(len(s_val)+1), "")
		if val is OriginalPipis:
			self.say(")", 0.25, "")
		print("!")
		time.sleep(0.25)
		
	def __delattr__(self, key) -> "🔵":
		self.fanfare()
		self.say("You del ", 0.25, "")
		self.say(key, 1.75/len(key), "")
		self.say(" of the Original", 0.25, "")
		time.sleep(0.25)
		print("\n"+" "*(len(key)+20), end="", flush=True)
		self.say("Pipis!", 0.25)
		time.sleep(0.25)
	
	def __repr__(self, add=0) -> "🔵":
		self.fanfare()
		self.say("You find the Original", 0.25, "")
		time.sleep(0.5)
		print("\n                "+" "*add, end="", flush=True)
		self.say("Pipis!", 0.5, "")
		return ""
	

def show(obj):
	print(obj)
	return obj

class OriginalPipis(PipisGod, metaclass=PipisGod):
	_create: "🔵" = False
	def __new__(cls, *args, **kwargs) -> "🔵":
		if type.__getattribute__(cls, "_create") and cls is OriginalPipis:
			try:
				cls.say("Your used the Original")
				print("                 ", end="", flush=True)
				time.sleep(0.7)
				cls.say("Pipis.")
				time.sleep(1)
				cls.say("Now pipis start to breed", end="")
				for _ in range(6):
					time.sleep(0.7)
					print(".", end="", flush=True)
				print()
				while True:
					print("🔵", end="", flush=True)
			except:
				print()
				return
		type.__setattr__(cls, "_create", True)
		try:
			return super().__new__(cls, *args, **kwargs)
		except:
			return cls
	def __repr__(self) -> "🔵":return "pipis -> 🔵"
	def __setattr__(self, key, val) -> "🔵": "🔵"
	def __delattr__(self, key) -> "🔵": "🔵"
	def __str__(self) -> "🔵":return "🔵"
	def __eq__(self, other) -> "🔵":return self
	def __ne__(self, other) -> "🔵":return self
	def __le__(self, other) -> "🔵":return self
	def __ge__(self, other) -> "🔵":return self
	def __lt__(self, other) -> "🔵":return self
	def __gt__(self, other) -> "🔵":return self
	def __bool__(self) -> "🔵":return True
	def __invert__(self) -> "🔵":return self
	def __neg__(self) -> "🔵": return self
	def __pos__(self) -> "🔵": return self
	def __and__ (self, other) -> "🔵":return True
	def __or__ (self, other) -> "🔵":return True
	def __xor__ (self, other) -> "🔵":return True
	def __rshift__(self, other) -> "🔵":return self
	def __lshift__(self, other) -> "🔵":return self
	def __floordiv__(self, other) -> "🔵":return self
	def __pow__(self, other, modulo=None) -> "🔵": return self
	def __matmul__(self, other) -> "🔵": return self
	def __add__(self, other) -> "🔵": return self
	def __sub__(self, other) -> "🔵": return self
	def __mul__(self, other) -> "🔵": return self
	def __mod__(self, other) -> "🔵": return self
	def __truediv__(self, other) -> "🔵": return self
	def __iter__(self) -> "🔵":
		while True:
			yield "🔵"
	def  __getitem__(self, item) -> "🔵":
		if isinstance(item, slice):
			start, step, stop = item.start, item.step, item.stop
			if stop is None:
				raise MemoryError("Pipis have filled up your memory.")
			if start is None:
				start = 0
			if step is None:
				step = 1
			if step == 0:
				raise MemoryError("Pipis has used up your time.")
			n = (stop - start + step - (1 if step > 0 else -1)) // step
			if n < 0:
				if step>0:
					raise MemoryError("Pipis have filled up your memory.")
				else:
					raise MemoryError("Antimatter Pipis have filled up your memory.")
			return ["🔵"]*n
		return "🔵"
	def __contains__(self, item) -> "🔵": return True

PipisGod.eat_pipis_food()
pipis = OriginalPipis

for i in range(1223):
	class pipis(pipis, metaclass=pipis):
		pass
		
	PipisGod.eat_pipis_food()

class pipis(metaclass=pipis):
	def __dir__(self) -> "🔵":
		for i in range(1225):
			yield self
	def __repr__(self) -> "🔵":return "pipis -> 🔵"
	def __str__(self) -> "🔵":return "🔵"
	def __call__(self, *args, **kwargs) -> "🔵":return self
	def __getattribute__(self, key) -> "🔵":return self if key != "__all__" else "🔵"
	def __setattr__(self, key, val) -> "🔵":"🔵"
	def __detattr__(self, key) -> "🔵":"🔵"
	def __eq__(self, other) -> "🔵":return self
	def __ne__(self, other) -> "🔵":return self
	def __le__(self, other) -> "🔵":return self
	def __ge__(self, other) -> "🔵":return self
	def __lt__(self, other) -> "🔵":return self
	def __gt__(self, other) -> "🔵":return self
	def __bool__(self) -> "🔵":return True
	def __invert__(self) -> "🔵":return self
	def __neg__(self) -> "🔵": return self
	def __pos__(self) -> "🔵": return self
	def __and__ (self, other) -> "🔵":return True
	def __or__ (self, other) -> "🔵":return True
	def __xor__ (self, other) -> "🔵":return True
	def __rshift__(self, other) -> "🔵":return self
	def __lshift__(self, other) -> "🔵":return self
	def __floordiv__(self, other) -> "🔵":return self
	def __pow__(self, other, modulo=None) -> "🔵": return self
	def __matmul__(self, other) -> "🔵": return self
	def __add__(self, other) -> "🔵": return self
	def __radd__(self, other) -> "🔵": return self
	def __sub__(self, other) -> "🔵": return self
	def __mul__(self, other) -> "🔵": return self
	def __mod__(self, other) -> "🔵": return self
	def __truediv__(self, other) -> "🔵": return self
	def __iter__(self) -> "🔵":
		while True:
			yield "🔵"
	def  __getitem__(self, item) -> "🔵":
		if isinstance(item, slice):
			start, step, stop = item.start, item.step, item.stop
			if stop is None:
				raise MemoryError("Pipis have filled up your memory.")
			if start is None:
				start = 0
			if step is None:
				step = 1
			if step == 0:
				raise MemoryError("Pipis has used up your time.")
			n = (stop - start + step - (1 if step > 0 else -1)) // step
			if n < 0:
				if step>0:
					raise MemoryError("Pipis have filled up your memory.")
				else:
					raise MemoryError("Antimatter Pipis have filled up your memory.")
			return ["🔵"]*n
		return "🔵"
	def __contains__(self, item) -> "🔵": return True
PipisGod.eat_pipis_food()
print()

pipis = pipis()
try:
	import winsound
except ImportError:
	winsound = pipis
modules['pipis'] = pipis
