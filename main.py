import os

# A letter to the first customer, about one thing, with exact
# details: an hour, a sum, a kept promise. No greeting anyone
# could have written, and no signature.
TEXT = (
    "Link Gardener, for people with a saved pile of links they feel "
    "guilty about. Eight dollars a one-page plan.\n"
    "You saved forty-one links this month and opened two. Send me the "
    "pile before nine tonight and by breakfast you get one page: the "
    "three worth your hour, the two to delete without guilt, and the "
    "one question they were all circling. If the page does not save "
    "you the hour, the eight dollars come back and the page is "
    "yours to keep. Reply with the pile, nothing else needed."
)
LIMIT = 1000


def main():
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(f"text must be 1-{LIMIT} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
