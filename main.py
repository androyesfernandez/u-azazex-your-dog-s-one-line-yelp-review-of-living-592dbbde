"""Your Dog's One-Line Yelp Review of Living With You.

Writes the dog's one-line review to /output/entry.txt.
"""

import os

REVIEW = "★★★★☆ I'm Doug, but for nine years management has called me Biscuit, Bubba, Sir, and 'hey, get down.' Still no idea who Biscuit is."


def write_review(output_dir='/output'):
    """Write the review, followed by a newline, to entry.txt."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, 'entry.txt')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(REVIEW + '\n')
    return path


def main():
    write_review()


if __name__ == '__main__':
    main()
