

class FakeRegistry:
    def __init__(self, characters):
        self._characters = characters

    def all(self):
        return self._characters
