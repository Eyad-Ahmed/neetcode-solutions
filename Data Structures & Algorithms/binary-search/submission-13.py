import logging

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # logging.basicConfig(level=logging.DEBUG)
        logging.debug(f'\n nums: {nums} \n target: {target}')

        L, R = 0, len(nums) - 1
        logging.debug(f'\n Setting up L & R Pointers \n L = {L} \n R = {R}')

        while L <= R:
            M = ( L + R ) // 2
            logging.debug(f'\n M = {M}')
            if nums[M] > target:
                logging.debug(f'\n Number at M > target')
                R = M - 1
                logging.debug(f'\n Moved Right Pointer... R = {R}')
            elif nums[M] < target:
                logging.debug(f'\n Number at M < target')
                L = M + 1
                logging.debug(f'\n Moved Left Pointer... L = {L}')
            else:
                logging.debug(f'\n Number at M == target')
                return M
        
        logging.debug(f"\n Couldn't find the target. Returning -1")
        return -1