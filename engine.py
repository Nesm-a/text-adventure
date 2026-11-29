WORLD = {
    "cabin": {"desc": "A dusty cabin. A door leads north.", "exits": {"north": "forest"}, "items": ["lamp"]},
    "forest": {"desc": "Tall trees. A cave lies east, the cabin south.", "exits": {"south": "cabin", "east": "cave"}, "items": ["key"]},
    "cave": {"desc": "A dark cave. There is a locked chest.", "exits": {"west": "forest"}, "items": [], "needs": "lamp"},
}

class Game:
    def __init__(self, world=WORLD):
        self.world = {k: {**v, "items": list(v["items"])} for k, v in world.items()}
        self.here, self.bag, self.won = "cabin", [], False

    def look(self):
        r = self.world[self.here]
        items = f" You see: {', '.join(r['items'])}." if r["items"] else ""
        return r["desc"] + items

    def do(self, line):
        words = line.lower().split()
        if not words: return "Say something."
        cmd, arg = words[0], " ".join(words[1:])
        if cmd == "look": return self.look()
        if cmd == "go":
            dest = self.world[self.here]["exits"].get(arg)
            if not dest: return "You can't go that way."
            if self.world[dest].get("needs") and self.world[dest]["needs"] not in self.bag:
                return f"It is too dark. You need the {self.world[dest]['needs']}."
            self.here = dest
            return self.look()
        if cmd == "take":
            if arg in self.world[self.here]["items"]:
                self.world[self.here]["items"].remove(arg); self.bag.append(arg)
                return f"Taken: {arg}."
            return "Nothing like that here."
        if cmd == "open" and arg == "chest" and self.here == "cave":
            if "key" in self.bag:
                self.won = True; return "The chest opens. You win!"
            return "It is locked."
        if cmd == "inventory": return ", ".join(self.bag) or "Empty."
        return "I don't understand."

if __name__ == "__main__":
    g = Game(); print(g.look())
    while not g.won:
        print(g.do(input("> ")))
