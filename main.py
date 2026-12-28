# The line you say to your alarm clock, half asleep and bargaining.
# Snooze promises work when they are absurdly specific: nobody
# vows to "be better", they vow to own matching socks. The two
# promises escalate from wardrobe to inbox, which maps exactly
# how a sleepy brain inflates five minutes into a new personality.
# "Before noon" is the tell that the new personality is fictional;
# a real morning person would say before nine.

import os

# Two beats: the ask, then the impossible collateral.
ask = "Five more minutes"
promise = (
    "and I swear I'll become a person who owns matching socks "
    "and answers emails before noon."
)
sentence = ask + " " + promise

# Brief checks: one line, 1 to 160 characters, no explanation.
assert "\n" not in sentence
assert "http" not in sentence and "@" not in sentence
assert 1 <= len(sentence) <= 160, len(sentence)

# The grader reads /output/entry.txt; create the folder if a
# local test run happens somewhere without it.
output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(sentence + "\n")

# Echo it so a human running the file sees exactly what was judged.
print(sentence)

# Revision note: an earlier draft promised to go to the gym,
# which is the promise everyone makes. Matching socks is the
# smaller, sadder vow, and small sad vows read as true.
