import time
import random

from pyflarum import FlarumUser
from actions import post_discussion, select_post, like_post, post_comment, get_session, select_discussion
from personas import PersonaManager
from prompts import get_prompt
from gen_ai import generate_post, generate_heading

users = []




def get_creds():
    with open("users.csv", "r") as f:
        for line in f:
            username, password = line.strip().split(",")
            users.append((username, password))
    return users



def wait_random(min=1, max=3000):
    wait = random.randint(min, max)
    print(f"Waiting {wait} seconds")
    time.sleep(wait)

if __name__ == "__main__":
    users = get_creds()
    persona_manager = PersonaManager()

    while True:
        try:
            wait_random()

            # Post a discussion
            creds = users[random.randint(0, len(users) - 1)]

            username = creds[0]
            password = creds[1]
            user = get_session(username, password)

            persona = persona_manager.get_persona(username)

            # Get a random user
            # Decide which action to take
            # Post a discussio
            if random.random() < 0.5:
                # Post a like
                print("Posting a like")
                post = select_post(user)
                like_post(user, post)
                
            elif random.random() < 0.8:
                # Post a comment
                print("Posting a comment")
                post = select_post(user)
                prompt = get_prompt(persona, context=post.contentHtml)
                comment = generate_post(prompt, max_tokens=100)
                post_comment(user, post, comment)
                
            else:
                # Post a discussion
                print("Posting a discussion")
                prompt = get_prompt(persona)
                post = generate_post(prompt, max_tokens=1000)
                heading = generate_heading(post)

                post_discussion(user, heading, post)
        except Exception as e:
            print(f"Error: {e}")
            continue





