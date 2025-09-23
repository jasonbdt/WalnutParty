"""
When squirrels get together for a party, they like to have walnuts.
A squirrel party is successful when the number of walnuts is between
40 and 60, inclusive. Unless it is the weekend, in which case there
is no upper bound on the number of walnuts.

Return True if the party with the given values is successful,
or False otherwise.
"""


def walnut_party(walnuts: int, is_weekend: bool) -> bool:
    if is_weekend:
        if walnuts >= 40:
            return True
    else:
        if 40 <= walnuts <= 60:
            return True

    return False


def first_substr(word: str, char: str) -> str | None:
    if isinstance(word, str) and isinstance(char, str):
        start_index = word.find(char)
        if start_index > -1:
            word_length = len(word)
            end_index = start_index + 3

            if end_index <= word_length:
                return word[start_index:end_index]

    return None


def main() -> None:
    result = walnut_party(40, True)
    print(result)


if __name__ == '__main__':
    main()
