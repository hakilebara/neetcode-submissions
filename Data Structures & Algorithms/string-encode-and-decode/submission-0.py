class Solution:

    def encode(self, strs: List[str]) -> str:
        """
        I want to encode list of strings into a single encoded string.
        I need to find an encoding system
        I will take the lenght of the string and '#' to mark the begining
        and the nb of char that form a word

        "Hello" "World" "a#b"
        "5#Hello5#World3#a#b

        CHALLENGES:
        - how to deal with numbers whose length > 9 
            # tell me when the numbers stops

        """
        result = ""
        for s in strs:
            n = len(s)
            result += f"{n}#{s}"
        return result

    def decode(self, s: str) -> List[str]:
        """
        eg.
        5#Hello5#World
        0123456789


        """
        i = 0
        
        result = []
        while i < len(s):
            wrd_size = 0
            curr_wrd = ""

            while s[i].isdigit():
                wrd_size = wrd_size * 10 + int(s[i])
                i += 1

            i += 1 # skip '#'

            for j in range(i, i + wrd_size):
                curr_wrd += s[j]

            i += wrd_size
           
            result.append(curr_wrd)
        return result


            
        

