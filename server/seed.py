from server.config import app, db
from server.models import User, Post, Comment


with app.app_context():

    print("Clearing database...")

    Comment.query.delete()
    Post.query.delete()
    User.query.delete()

    # Create users
    user1 = User( username="Drake", email="Drake@example.com")
    user1.password_hash = "password123"

    user2 = User( username="mejja", email="mejja@example.com")
    user2.password_hash = "ekamawe"

    db.session.add_all([user1, user2])
    db.session.commit()

    # Create posts
    post1 = Post( title="Morning Workout", content="30 pushups and a 5 km run.", user_id=user1.id )

    post2 = Post( title="Study Notes", content="Reviewed Flask relationships today.", user_id=user1.id)

    post3 = Post( title="Weekend Plan", content="Go hiking with friends.", user_id=user2.id , post=post1 )

    db.session.add_all([post1, post2, post3])
    db.session.commit()

    # Create comments
    comment1 = Comment(content="Great workout!", user_id=user2.id, post_id=post1.id , post=post1)

    comment2 = Comment( content="Nice notes.", user_id=user1.id, post_id=post3.id )

    db.session.add_all([comment1, comment2])
    db.session.commit()

    print("Database seeded successfully!")