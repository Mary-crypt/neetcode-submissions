class Solution:
    def encode(self, strs):
        # Store each string as: length#string
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, encoded_string):
        decoded = []
        i = 0

        while i < len(encoded_string):
            # Find the delimiter separating the length from the string
            j = i
            while encoded_string[j] != "#":
                j += 1

            length = int(encoded_string[i:j])
            start = j + 1
            end = start + length

            decoded.append(encoded_string[start:end])
            i = end

        return decoded
