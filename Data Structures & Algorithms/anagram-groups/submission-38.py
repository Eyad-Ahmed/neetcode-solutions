from typing import FrozenSet, List, Tuple, Dict
import logging

logger = logging.getLogger(__name__)

logging.basicConfig(level=logging.DEBUG)

class Solution:
        
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map : Dict[ Tuple[int], List[str]] = {}

        for s in strs:
            str_fingerprint : List(int) = [0] * 26
            for char in s:
                order = ord(char) - 97
                # logging.debug(f'ordinal value of letter "{char}" is {order}')
                str_fingerprint[order] += 1
            str_fingerprint_tuple = tuple(str_fingerprint)
            if str_fingerprint_tuple in map.keys():
                map[tuple(str_fingerprint)] += [s]
            else:
                map[tuple(str_fingerprint)] = [s]

        return list(map.values())

