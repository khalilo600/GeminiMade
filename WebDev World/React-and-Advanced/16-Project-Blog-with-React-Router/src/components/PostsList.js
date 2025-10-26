import React from 'react';
import { Link } from 'react-router-dom';
import posts from '../data/posts';

function PostsList() {
  return (
    <div>
      <h2>All Blog Posts</h2>
      <ul className="post-list">
        {posts.map(post => (
          <li key={post.id} className="post-item">
            <h3>{post.title}</h3>
            <p>By {post.author} on {post.date}</p>
            <p>{post.excerpt}</p>
            <Link to={`/posts/${post.id}`}>Read More</Link>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default PostsList;
