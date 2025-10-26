import React from 'react';
import { useParams, Link } from 'react-router-dom';
import posts from '../data/posts';

function SinglePost() {
  const { id } = useParams();
  const post = posts.find(p => p.id === parseInt(id));

  if (!post) {
    return (
      <div>
        <h2>Post Not Found</h2>
        <p>The post you are looking for does not exist.</p>
        <Link to="/posts" className="back-link">Back to all posts</Link>
      </div>
    );
  }

  return (
    <div className="single-post">
      <h2>{post.title}</h2>
      <p className="meta">
        <span>By {post.author}</span>
        <span>on {post.date}</span>
      </p>
      <div dangerouslySetInnerHTML={{ __html: post.content }} />
      <Link to="/posts" className="back-link">Back to all posts</Link>
    </div>
  );
}

export default SinglePost;
