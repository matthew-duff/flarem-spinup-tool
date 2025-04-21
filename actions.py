from pyflarum.client.flarum.core.discussions import PreparedDiscussion, Discussion
from pyflarum.client.flarum.core.posts import PreparedPost, Post
from pyflarum.client import FlarumUser
from pyflarum.client.flarum.core.filters import Filter
from pyflarum.client.extensions import absolutely_all
import random

def get_session(username, password):
    User = FlarumUser(
        forum_url="https://community.tingly.cloud",
        username_or_email=username,
        password=password,
        extensions=[absolutely_all.AbsolutelyAllExtension]
    )
    return User

def post_discussion(user: FlarumUser, title: str, content: str):
    to_post = PreparedDiscussion(user=user, title=title, content=content)
    posted = to_post.post()
    return posted.url

def post_comment(user: FlarumUser, post: Post, content: str):
    """
    Posts a comment replying to a specific post.

    Args:
        user: The authenticated FlarumUser object.
        post: The Post object to reply to.
        content: The text content of the comment to post.

    Returns:
        The URL of the newly posted comment, or None if an error occurs.
    """
    try:
        reply = PreparedPost(user=user, content=content)
        print(f"Posting reply to post {post.id} (number {post.number})...")
        posted_reply: Post = post.reply_to(reply)

        if posted_reply and hasattr(posted_reply, 'url'):
             print(f"Successfully posted comment: {posted_reply.url}")
             return posted_reply.url
        else:
            # This might happen if the reply_to succeeded but the returned object is unexpected
            print(f"Error: Reply posted to post {post.id}, but couldn't get URL from response.")
            return None
    except Exception as e:
        print(f"An error occurred during post_comment to post {post.id}: {e}")
        return None

def select_post(user: FlarumUser):
    """
    Selects a random post from a random recent discussion.

    Args:
        user: The authenticated FlarumUser object.

    Returns:
        A random Post object, or None if an error occurs or no suitable post is found.
    """
    attempts = 3
    while attempts > 0:
        try:
            # 1. Get recent discussions (using the library's intended method)
            print(f"Attempt {4-attempts}/3: Fetching recent discussions...")
            # Fetching discussions - removed unsupported limit/sort arguments
            discussions = user.get_discussions()
            if not discussions:
                print("Error: No discussions found on the forum.")
                return None # No discussions at all
            print(f"Found {len(discussions)} discussions.")

            # 2. Select a random discussion
            random_discussion: Discussion = random.choice(discussions)
            print(f"Selected discussion ID: {random_discussion.id} - Title: '{random_discussion.title}'")

            return random_discussion.data

        except Exception as e:
            print(f"An error occurred during select_post (attempt {4-attempts}): {e}")
            attempts -= 1
            if attempts <= 0:
                 print("Max attempts reached for selecting a post.")
                 return None
            print("Retrying post selection...")
            # Optional: add a small delay here?
            # time.sleep(1)
            
    return None # Should only be reached if all attempts fail

def like_post(user: FlarumUser, post: Post):
    # It's usually better to work with IDs if possible, but using URL if that's what's available
    # Note: Creating a Post object with just URL might not be enough for all actions.
    # It's safer if select_post returns the Post object directly.
    print(f"Attempting to like post: {post.id}")
    try:
        post.like()
        return post.url
        
    except Exception as e:
        print(f"An error occurred during like_post for {post_url}: {e}")
        return None
