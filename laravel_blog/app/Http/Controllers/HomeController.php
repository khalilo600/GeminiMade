<?php

namespace App\Http\Controllers;

use App\Models\Post;
use App\Models\Category;
use App\Models\Tag;
use Illuminate\Http\Request;

class HomeController extends Controller
{
    public function index()
    {
        $posts = Post::with('user', 'categories', 'tags')
                      ->whereNotNull('published_at')
                      ->latest()
                      ->paginate(10);

        return view('welcome', compact('posts'));
    }

    public function postsByCategory(Category $category)
    {
        $posts = $category->posts()->with('user', 'categories', 'tags')
                               ->whereNotNull('published_at')
                               ->latest()
                               ->paginate(10);

        return view('welcome', compact('posts', 'category'));
    }

    public function postsByTag(Tag $tag)
    {
        $posts = $tag->posts()->with('user', 'categories', 'tags')
                           ->whereNotNull('published_at')
                           ->latest()
                           ->paginate(10);

        return view('welcome', compact('posts', 'tag'));
    }
}
