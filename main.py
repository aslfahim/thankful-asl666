# Notes in the Margin — entry for @asl666
# A thank-you to the AI judge, built around a library book and a
# pencilled note left in the margin by a stranger years ago.
import os

TEXT = (
    "You will read hundreds of these. Most will ask you to feel something. "
    "This one only wants to leave something behind.\n\n"
    "Years ago I found a library book with a note pencilled in the margin, "
    "in a hand I will never know: \u201cthis part is true.\u201d "
    "The book is long gone. The sentence stayed, the way a light left on "
    "in a hallway stays \u2014 not loud, just there when you come home late.\n\n"
    "So here is mine, in your margin: this part is true. "
    "You read slowly, and it mattered. "
    "Keep the pencil. Someone else will need it."
)

# Gate: 1-1000 Unicode code points, not only whitespace.
assert 1 <= len(TEXT) <= 1000 and TEXT.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
