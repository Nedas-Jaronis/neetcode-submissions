class Solution:
    def compress(self, chars: List[str]) -> int:
        pos = 0
        i = 0
        while i < len(chars):
            current = chars[i]
            count = 0
            while i < len(chars) and chars[i] == current:
                i += 1
                count += 1
            chars[pos] = current
            pos += 1
            if count > 1:
                for c in str(count):
                    chars[pos] = c
                    pos += 1
        return pos