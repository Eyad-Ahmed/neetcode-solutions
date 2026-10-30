class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return self.create_frequency_map(s) == self.create_frequency_map(t)

    def create_frequency_map(self, st : str) -> dict:
        return {character: st.count(character) for character in set(st)}