#!/usr/bin/python3
"""Module that fetches posts from JSONPlaceholder and processes them."""
import csv
import requests

URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_and_print_posts():
    """Fetch all posts, print the status code and the post titles."""
    response = requests.get(URL)
    print("Status Code: {}".format(response.status_code))
    if response.status_code == 200:
        posts = response.json()
        for post in posts:
            print(post["title"])


def fetch_and_save_posts():
    """Fetch all posts and save id, title and body into posts.csv."""
    response = requests.get(URL)
    if response.status_code == 200:
        posts = [
            {"id": post["id"], "title": post["title"], "body": post["body"]}
            for post in response.json()
        ]
        with open("posts.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "title", "body"])
            writer.writeheader()
            writer.writerows(posts)
