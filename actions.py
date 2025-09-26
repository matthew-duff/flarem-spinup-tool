from pyflarum.client.flarum.core.discussions import PreparedDiscussion, Discussion
from pyflarum.client.flarum.core.posts import PreparedPost, Post
from pyflarum.client import FlarumUser
from pyflarum.client.flarum.core.filters import Filter
from pyflarum.client.extensions import absolutely_all
from pyflarum.client.extensions.flarum import Flarum_Likes
import random
import os

def get_session(username, password, forum_url: str = None):
    print(f"Attempting to get session for {username}...")
    try:
        base_url = forum_url or os.getenv("FLARUM_BASE_URL")
        if not base_url:
            raise ValueError("FLARUM_BASE_URL is not set. Please set it in your environment (e.g., .env).")

        user = FlarumUser(
            forum_url=base_url,
            username_or_email=username,
            password=password,
            extensions=[
                absolutely_all.AbsolutelyAllExtension,
                Flarum_Likes.LikesExtension
            ]
        )
        print(f"  Successfully logged in as {username}")
        return user
    except Exception as e:
        print(f"  Error during session creation/login for {username}: {e}")
        return None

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

def select_post(user: FlarumUser, discussion: bool = False):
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
            # 1. Get recent discussions 
            print(f"Attempt {4-attempts}/3: Fetching recent discussions...")
            discussions = user.get_discussions() 
            if not discussions:
                print("Error: No discussions found on the forum.")
                return None 
            print(f"Found {len(discussions)} discussions.")

            # 2. Select a random discussion
            random_discussion: Discussion = random.choice(discussions)
            print(f"Selected discussion ID: {random_discussion.id} - Title: '{random_discussion.title}'")

            if discussion:
                discussion = random_discussion.get_full_data()
                return discussion

            # 3. Get posts from that discussion using user.get_posts and Filter
            print(f"Fetching posts for discussion {random_discussion.id}...")
            posts = user.get_posts(Filter(ids=[random_discussion.id])) # Reverted this line
            if not posts:
                # This discussion might genuinely have no posts (e.g., only deleted/hidden ones visible)
                # Or there might be an issue fetching them.
                print(f"Warning: No posts found or fetched for discussion {random_discussion.id}. Retrying with a different discussion...")
                attempts -= 1
                continue # Try fetching another discussion
            print(f"Found {len(posts)} posts in discussion {random_discussion.id}.")

            # 4. Select a random post 
            random_post: Post = random.choice(posts)
            print(f"Selected post ID {random_post.id} (number {random_post.number}).")
            return random_post # Success!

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

def select_discussion(user: FlarumUser):
    """
    Selects a random discussion from the user's discussions.

    Args:
        user: The authenticated FlarumUser object.

    """
    return select_post(user, discussion=True)


def like_post(user: FlarumUser, post: Post):
    # The object from select_post might be PostFromBulk.
    # Fetching by ID might yield a more complete object.
    print(f"Attempting to like post ID: {post.id}")
    try:
        # Fetch the post explicitly by its ID first
        print(f"  Fetching full post data for ID {post.id}...")
        post_to_like = user.get_post_by_id(post.id)
        
        if not post_to_like:
            print(f"  Error: Could not fetch post with ID {post.id}.")
            return None
            
        print(f"  Calling like() method on post {post_to_like.id}...")
        # Call like() on the newly fetched object
        liked_post = post_to_like.like()
        
        # Check if the like operation returned the object (some methods might return None or bool)
        if liked_post and hasattr(liked_post, 'url'):
            print(f"  Successfully liked post: {liked_post.url}")
            return liked_post.url
        elif post_to_like: # If like() doesn't return the object, return original url
             print(f"  Like action performed on post {post_to_like.id}. Returning original URL: {post_to_like.url}")
             return post_to_like.url
        else:
            print(f"  Like action potentially performed, but couldn't confirm or get URL.")
            return None
        
    except AttributeError as ae:
        print(f"  AttributeError during like_post for ID {post.id}: {ae}. Does the Post object have a 'like' method?")
        return None
    except Exception as e:
        print(f"  An error occurred during like_post for ID {post.id}: {e}")
        return None
