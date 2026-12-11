#!/usr/bin/env python3
"""Story Prompt Generator - spark your next story with characters, settings and twists."""
import argparse, random

GENRES = ["sci-fi", "fantasy", "mystery", "horror", "romance", "adventure", "thriller"]
PROTAGONISTS = ["a retired detective", "a teenage inventor", "a time-travelling chef",
    "a robot learning to feel", "a librarian with a secret", "a space pirate",
    "a young wizard who hates magic", "an AI trapped in a phone"]
SETTINGS = ["a floating city", "a haunted library", "a colony on Mars", "a village where nobody sleeps",
    "an underwater kingdom", "a school for spies", "a train that never stops", "a town stuck in 1987"]
CONFLICTS = ["must stop a war before it starts", "discovers a letter from their future self",
    "loses their memory every sunrise", "finds a door that should not exist",
    "is the only one who can see the monster", "must protect a secret that could change the world"]
TWISTS = ["the villain is their best friend", "it was all a simulation",
    "the treasure was inside them all along", "time has been looping for 100 years",
    "the hero was the villain all along", "nobody else remembers the event"]

def generate(genre=None, count=3, seed=None):
    if seed is not None:
        random.seed(seed)
    prompts = []
    for _ in range(count):
        g = genre or random.choice(GENRES)
        prompts.append(f"[{g}] {random.choice(PROTAGONISTS).capitalize()} in {random.choice(SETTINGS)} "
                       f"{random.choice(CONFLICTS)}. Twist: {random.choice(TWISTS)}.")
    return prompts

def main():
    p = argparse.ArgumentParser(description="Generate creative story prompts.")
    p.add_argument("--genre", choices=GENRES, default=None)
    p.add_argument("--count", type=int, default=3)
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args()
    print("Story Prompt Generator\n" + "-" * 45)
    for i, pr in enumerate(generate(args.genre, args.count, args.seed), 1):
        print(f"{i}. {pr}\n")

if __name__ == "__main__":
    main()
